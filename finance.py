"""CapitalGuard's dated issuer-to-portfolio contract and deterministic decision."""
import json
import math
from decimal import Decimal
from dataclasses import asdict, dataclass
from datetime import date
from pathlib import Path

from coursework import config, model, portfolio

ROOT = Path(__file__).resolve().parent
AS_OF = date.fromisoformat(config.AS_OF)
SCENARIOS = ("low", "base", "high")
ROUNDING_TOLERANCE_USDM = 1e-6
BOUNDS = {
    "aws_growth_pp": (-10.0, 5.0, "AWS annual growth shift. −10 pp reproduces the inherited AWS slowdown; +5 pp is half that severity for an upside probe."),
    "gross_margin_pp": (-1.0, 1.0, "Consolidated gross margin shift. Uses the inherited low/high one-point stress."),
    "future_capex_pct": (-10.0, 10.0, "Relative FY2027–30 cash capex shift. Uses the inherited ±10% range; FY2026 remains fixed."),
}


@dataclass(frozen=True)
class Drivers:
    aws_growth_pp: float = 0
    gross_margin_pp: float = 0
    future_capex_pct: float = 0

    def __post_init__(self):
        for name, value in asdict(self).items():
            lower, upper, _ = BOUNDS[name]
            if type(value) not in (int, float) or not math.isfinite(value) or not lower <= value <= upper:
                raise ValueError(f"{name} must be finite and within [{lower}, {upper}]")


@dataclass(frozen=True)
class IssuerEvidence:
    issuer: str
    as_of: date
    currency: str
    headroom_unit: str
    model_version: str
    scenario: str
    min_cash_headroom: float
    min_headroom_year: int
    accounting_valid: bool
    funding_feasible: bool
    reference_price: float
    defensible_range_usd_per_share: tuple[float, float] | None


@dataclass(frozen=True)
class PortfolioSnapshot:
    as_of: date
    currency: str
    balance: float
    horizon_years: int
    cash_weight: float
    fund_amzn_weight: float
    amzn_stress_loss: float
    evidence_type: str


@dataclass(frozen=True)
class Mandate:
    max_direct: float = .05
    max_aggregate: float = .10
    min_reserve: float = .10
    max_stress_contribution: float = .01
    min_margin_of_safety: float = .20


def finite_number(value):
    return type(value) in (int, float) and math.isfinite(value)


def load_snapshot(path=ROOT / "data" / "portfolio_fixture.json"):
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or set(data) != set(PortfolioSnapshot.__dataclass_fields__):
        raise ValueError("Unexpected portfolio evidence fields")
    if not isinstance(data["as_of"], str):
        raise ValueError("Portfolio evidence requires an ISO date")
    return PortfolioSnapshot(**{**data, "as_of": date.fromisoformat(data["as_of"])})


def financing_sensitivity(case="base", drivers=Drivers()):
    """Development diagnostics under alternative funding capacity and policy floors."""
    debt_without_2027 = model.fresh()["debt_net_change"]
    debt_without_2027[0] += config.BRIDGE["known_debt_issuance"]
    debt_without_2027[1] = 0
    cases = (
        ("Selected policy and financing", case, {}),
        ("$15bn policy floor", case, {"minimum_cash": 15000}),
        ("$35bn policy floor", case, {"minimum_cash": 35000}),
        ("No assumed FY2027 term issue", case, {"debt_net_change": debt_without_2027}),
        ("No modeled revolver draw", case, {"revolver_limit": 0}),
        ("Neither FY2027 term issue nor revolver draws", case,
         {"debt_net_change": debt_without_2027, "revolver_limit": 0}),
    )
    reports = []
    for label, scenario, override in cases:
        inputs, rows = model.forecast(
            scenario, override, aws_shift=drivers.aws_growth_pp / 100,
            margin_shift=drivers.gross_margin_pp / 100,
            capex_scale=1 + drivers.future_capex_pct / 100,
        )
        status = model.diagnose(rows, inputs)
        low = min(rows, key=lambda row: row["cash"])
        headroom = low["cash"] - inputs["minimum_cash"]
        reports.append({"case": label, "trough_year": low["year"],
                        "minimum_headroom_usdm": 0.0 if abs(headroom) <= ROUNDING_TOLERANCE_USDM else headroom,
                        "funding_feasible": status["funding_feasible"], "accounting_valid": status["accounting_valid"]})
    return reports


def corporate(case="base", drivers=Drivers()):
    if case not in SCENARIOS:
        raise ValueError("Unknown corporate scenario")
    result = model.evaluate(
        case, aws_shift=drivers.aws_growth_pp / 100,
        margin_shift=drivers.gross_margin_pp / 100,
        capex_scale=1 + drivers.future_capex_pct / 100,
    )
    annual = [
        {"year": row["year"], "sales": row["revenue"], "aws_sales": row["aws_revenue"],
         "gross_margin": result["inputs"]["gross_margin"][index],
         "cash_capex": row["capex"], "signed_fcff": row["fcff"],
         "ending_cash": row["cash"], "cash_floor": result["inputs"]["minimum_cash"],
         "cash_headroom": row["cash"] - result["inputs"]["minimum_cash"],
         "revolver_headroom": result["inputs"]["revolver_limit"] - row["revolver"],
         "net_term_debt": row["debt_net_change"], "securities_sales": row["securities_sale"],
         "revolver_draw": row["revolver_draw"], "revolver_balance": row["revolver"],
         "fcff_gap": row["fcff_gap"]}
        for index, row in enumerate(result["rows"])
    ]
    worst = min(annual, key=lambda row: row["cash_headroom"])
    minimum = worst["cash_headroom"]
    if abs(minimum) <= ROUNDING_TOLERANCE_USDM:
        minimum = 0.0
    evidence = IssuerEvidence(
        "AMZN", AS_OF, "USD", "USD millions", "capitalguard-v1", case, minimum,
        worst["year"], result["accounting_valid"], result["funding_feasible"], config.PRICE, None,
    )
    return evidence, annual, result


def allocate(issuer, snapshot, mandate=Mandate()):
    """Size a directly held, cash-funded sleeve and gate any positive recommendation."""
    if (issuer.issuer != "AMZN" or issuer.as_of != AS_OF or snapshot.as_of != issuer.as_of
            or issuer.currency != snapshot.currency or issuer.currency != "USD"
            or issuer.headroom_unit != "USD millions" or issuer.model_version != "capitalguard-v1"
            or issuer.scenario not in SCENARIOS or issuer.min_headroom_year not in range(2026, 2031)):
        raise ValueError("Issuer/portfolio contract mismatch (entity, cutoff, units, scenario or version)")
    if not all(finite_number(x) for x in (issuer.min_cash_headroom, issuer.reference_price, snapshot.balance)):
        raise ValueError("Nonfinite issuer or portfolio input")
    if (issuer.reference_price <= 0 or snapshot.balance <= 0 or type(snapshot.horizon_years) is not int
            or snapshot.horizon_years < 0 or type(issuer.accounting_valid) is not bool
            or type(issuer.funding_feasible) is not bool):
        raise ValueError("Invalid reference price, portfolio balance or horizon")
    bounded_rates = (*asdict(mandate).values(), snapshot.cash_weight, snapshot.fund_amzn_weight,
                     snapshot.amzn_stress_loss)
    if not all(finite_number(rate) and 0 <= rate <= 1 for rate in bounded_rates) or snapshot.amzn_stress_loss == 0:
        raise ValueError("Invalid mandate or portfolio percentage")
    if snapshot.evidence_type not in {"synthetic_training", "verified"}:
        raise ValueError("Unknown portfolio evidence type")

    indirect = portfolio.expected_return(
        (snapshot.cash_weight, 1 - snapshot.cash_weight), (0, snapshot.fund_amzn_weight)
    )
    limits = {
        "Direct issuer cap": mandate.max_direct,
        "Aggregate issuer cap less indirect exposure": mandate.max_aggregate - indirect,
        "Cash reserve headroom": snapshot.cash_weight - mandate.min_reserve,
        "Direct issuer stress loss budget": mandate.max_stress_contribution / snapshot.amzn_stress_loss,
    }
    ceiling = max(0.0, min(limits.values()))
    portfolio.validate_weights((snapshot.cash_weight - ceiling, 1 - snapshot.cash_weight, ceiling), 3)
    valuation_range = issuer.defensible_range_usd_per_share
    margin = None
    valuation_passes = False
    if valuation_range is not None:
        if not isinstance(valuation_range, (tuple, list)) or len(valuation_range) != 2:
            raise ValueError("Valuation range requires two bounds")
        low, high = valuation_range
        if not (finite_number(low) and finite_number(high) and 0 < low < high):
            raise ValueError("Valuation range must have ordered, positive, distinct bounds")
        margin = 1 - issuer.reference_price / low
        max_price = Decimal(str(low)) * (1 - Decimal(str(mandate.min_margin_of_safety)))
        valuation_passes = Decimal(str(issuer.reference_price)) <= max_price
    gates = {
        "Accounting reconciles": issuer.accounting_valid,
        "Projected corporate funding": issuer.funding_feasible and issuer.min_cash_headroom >= 0,
        "Defensible range and margin of safety": valuation_passes,
        "Verified portfolio evidence": snapshot.evidence_type == "verified",
        "Five-year minimum horizon": snapshot.horizon_years >= 5,
        "Existing liquid reserve meets floor": limits["Cash reserve headroom"] >= -1e-12,
        "Existing aggregate issuer exposure within cap": limits["Aggregate issuer cap less indirect exposure"] >= -1e-12,
        "Room under portfolio limits": ceiling > 1e-12,
    }
    eligible = all(gates.values())
    return {
        "eligible": eligible, "gates": gates, "limits": limits,
        "binding": [name for name, limit in limits.items() if math.isclose(limit, min(limits.values()))],
        "illustrative_ceiling": ceiling, "indirect_exposure": indirect, "margin_of_safety": margin,
        "at_ceiling": {"cash_weight": snapshot.cash_weight - ceiling, "direct_amzn": ceiling,
                       "aggregate_amzn": indirect + ceiling,
                       "direct_stress_loss": ceiling * snapshot.amzn_stress_loss},
        "recommended_direct_ceiling": ceiling if eligible else 0.0,
        "financial_action": "Consider a conditional pilot" if eligible else "Do not initiate direct Amazon exposure",
    }


def decision_attribution(allocation):
    """Group vetoes by decision purpose so overlapping mandate gates are counted once."""
    groups = (
        ("Accounting", ("Accounting reconciles",),
         "Reconcile statement roll-forwards and both signed FCFF calculations."),
        ("Issuer funding", ("Projected corporate funding",),
         "Reconcile financing and commitments. Require at least $0 headroom at every forecast year-end."),
        ("Valuation", ("Defensible range and margin of safety",),
         "Support a low valuation bound with an investable equity bridge, then test the decision-date price."),
        ("Portfolio evidence", ("Verified portfolio evidence",),
         "Verify fund holdings, indirect issuer exposure and accessible cash on the decision date."),
        ("Mandate and sizing", ("Five-year minimum horizon", "Existing liquid reserve meets floor",
                                "Existing aggregate issuer exposure within cap", "Room under portfolio limits"),
         "Confirm the horizon and preserve reserve, direct exposure, look-through and stress limits."),
    )
    gates = allocation["gates"]
    return [
        {"decision_area": name, "clears_gate": all(gates[key] for key in keys),
         "failed_checks": [key for key in keys if not gates[key]], "reopen_when": remedy}
        for name, keys, remedy in groups
    ]


def system_review(guard_valid=False, reviewer_disposition=None, model_flag=False):
    """Accepted interpretation advances review. Human reconciliation is still required."""
    if not guard_valid:
        return "REVISE", "Guarded filing evidence and personal review are pending."
    if reviewer_disposition is None and model_flag:
        return "DEFER", "The filing reviewer flagged a potential conflict. Verify it before committee use."
    if reviewer_disposition is None:
        return "REVISE", "The filing review passed its guards and awaits independent interpretation."
    if reviewer_disposition == "reconcile":
        return "DEFER", "An unresolved filing interpretation requires source reconciliation and retesting."
    if reviewer_disposition == "cleared":
        return "REVISE", "Filing review cleared. Independent reproducibility and mandate evidence still need sign-off."
    raise ValueError("Unknown reviewer disposition")


def known_answer():
    """Exxon Mobil, Damodaran, Valuation: Closing Thoughts, slide 5."""
    fcff = 58 - 3 - 1
    # One explicit year then a perpetuity. Same as immediate stable-growth capitalization.
    result = model.dcf([fcff * 1.02], .08, .02, fcff * 1.02**2)
    return {"fcff_usd_bn": fcff, "enterprise_usd_bn": result["enterprise_value"],
            "equity_usd_bn": result["enterprise_value"] - 10,
            "expected_enterprise_usd_bn": 918, "expected_equity_usd_bn": 908}


def visible_output(case="base", drivers=Drivers()):
    issuer, annual, result = corporate(case, drivers)
    snapshot = load_snapshot()
    allocation = allocate(issuer, snapshot)
    valuation = result["valuation"]
    core_keys = ("per_share", "wacc", "terminal_growth", "pv_explicit", "pv_terminal",
                 "enterprise_value", "terminal_dependence")
    return {"issuer_contract": asdict(issuer), "annual_usdm": annual,
            "drivers": asdict(drivers), "funding_errors": result["funding_errors"],
            "accounting_errors": result["accounting_errors"],
            "financing_sensitivity": financing_sensitivity(case, drivers),
            "valuation_core_diagnostic": {key: valuation[key] for key in core_keys} if valuation else None,
            "portfolio_case": asdict(snapshot), "allocation": allocation,
            "decision_attribution": decision_attribution(allocation),
            "committee_use": system_review(), "published_case": known_answer()}


if __name__ == "__main__":
    print(json.dumps(visible_output(), indent=2, default=str, allow_nan=False))
