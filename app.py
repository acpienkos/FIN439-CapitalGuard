"""CapitalGuard committee workspace."""
import json
from dataclasses import asdict, replace
from urllib.error import HTTPError, URLError

import altair as alt
import pandas as pd
import streamlit as st

from coursework import config, model
from evidence_review import (
    SYSTEM, aggregate_disposition, load_excerpts, personal_disposition, prompt, record, request_review, validate,
)
from finance import (
    BOUNDS, ROOT, SCENARIOS, Drivers, allocate, corporate, decision_attribution, financing_sensitivity,
    known_answer, load_snapshot, system_review, visible_output,
)

st.set_page_config(page_title="CapitalGuard | Committee Review", page_icon="CG", layout="wide")

st.markdown("""
<style>
[data-testid="stAppViewContainer"] .block-container {max-width: 1296px; padding-top: 2.1rem}
[data-testid="stMetric"] {padding: 12px 14px; border: 1px solid #dce5ee; border-radius: 10px; background: #f8fafc}
[data-testid="stMetricValue"] {font-variant-numeric: tabular-nums}
[data-testid="stSidebar"] {border-right: 1px solid #dce5ee}
[data-testid="stHeading"] h1 {letter-spacing: -.04em}
.cg-context {border-left: 4px solid #147f75; padding: .55rem .85rem; background: #edf7f5; border-radius: 5px; color: #123d38}
.cg-bridge {display: grid; grid-template-columns: minmax(0, 1fr) auto minmax(0, 1fr) auto minmax(0, 1fr); gap: .65rem; align-items: center; margin: .25rem 0 1rem}
.cg-bridge section {padding: .75rem; background: #f5f8fb; border: 1px solid #dce5ee; border-radius: 10px}
.cg-bridge b {display: block; font-size: 1.28rem; color: #172b45}
.cg-bridge small {color: #405974}
.cg-bridge > span {color: #147f75; font-weight: 800}
@media (max-width: 640px) {.cg-bridge {grid-template-columns: 1fr} .cg-bridge > span {display: none}}
</style>
""", unsafe_allow_html=True)

st.title("CapitalGuard")
st.write("Integrated Corporate Finance & Portfolio Risk Analysis")
st.caption("OpenAI Codex assisted with design, implementation and validation. Purdue GenAI Studio is the filing-review route. Andrew Pienkos owns the final analysis and decision after personal review.")
st.caption("For education only. This is not investment advice.")


def reset():
    st.session_state["scenario"] = "base"
    for key in BOUNDS:
        st.session_state[key] = 0.0


with st.sidebar:
    st.header("Corporate assumptions")
    st.session_state.setdefault("scenario", "base")
    st.selectbox("Scenario", SCENARIOS, index=None, format_func=str.title, key="scenario")
    sliders = {
        "aws_growth_pp": ("AWS growth shift (pp)", 1.0),
        "gross_margin_pp": ("Gross margin shift (pp)", .25),
        "future_capex_pct": ("FY2027–30 cash capex shift (%)", 2.5),
    }
    for key, (label, step) in sliders.items():
        lower, upper, rationale = BOUNDS[key]
        st.session_state.setdefault(key, 0.0)
        st.slider(label, lower, upper, value=None, step=step, key=key, help=rationale)
    st.button("Reset to base case", key="reset_base", on_click=reset)
    st.caption("Adjustments compound with the selected scenario. FY2026 cash capex stays fixed.")
    with st.expander("Why these bounds?"):
        for _, _, rationale in BOUNDS.values():
            st.write(rationale)

try:
    snapshot = load_snapshot()
    active_scenario = st.session_state["scenario"]
    drivers = Drivers(**{name: st.session_state[name] for name in BOUNDS})
    issuer, annual, result = corporate(active_scenario, drivers)
    allocation = allocate(issuer, snapshot)
except (OSError, TypeError, ValueError, KeyError) as error:
    st.error(f"Decision withheld because input validation failed. {error}")
    st.stop()

try:
    sources = load_excerpts()
    source_error = None
except (OSError, TypeError, ValueError, KeyError) as error:
    sources = {}
    source_error = str(error)

archived_packet = None
archived_judgments = {}
archive_dir = ROOT / "docs" / "evidence"
if sources:
    try:
        original = json.loads((archive_dir / "purdue-original-2.json").read_text(encoding="utf-8"))
        assessment = json.loads((archive_dir / "purdue-student-assessment.json").read_text(encoding="utf-8"))
        archived_packet = {**original, "validated": validate(original["raw_response"], sources),
                           "original_guard_error": original["guard_error"], "guard_error": None}
        archived_judgments = assessment["personal_dispositions"]
    except (OSError, ValueError, TypeError, KeyError):
        archived_packet = None

using_archive = archived_packet is not None and "review_packet" not in st.session_state
review_packet = archived_packet if using_archive else st.session_state.get("review_packet")
valid_review = bool(sources and review_packet and review_packet["validated"] is not None)
judgments = archived_judgments if using_archive else st.session_state.get("review_judgments", {})
use_action, use_reason = system_review(
    valid_review,
    aggregate_disposition(review_packet, sources, judgments) if valid_review else None,
    model_flag=valid_review and any(item["needs_review"] for item in review_packet["validated"]["events"]),
)

st.markdown(
    f'<div class="cg-context"><strong>AMZN · {issuer.as_of:%b %d, %Y}</strong> historical cutoff '
    f'&nbsp; | &nbsp; {active_scenario.title()} scenario &nbsp; | &nbsp; Synthetic portfolio, USD</div>',
    unsafe_allow_html=True,
)
metrics = st.columns(4)
headroom_label = f"${abs(issuer.min_cash_headroom) / 1000:,.2f}bn"
if issuer.min_cash_headroom < 0:
    headroom_label = "−" + headroom_label
metrics[0].metric(f"Cash headroom · FY{issuer.min_headroom_year}", headroom_label,
                  help="Lowest modeled year-end cash less the policy floor.")
metrics[1].metric("Direct allocation ceiling", f"{allocation['recommended_direct_ceiling']:.2%}")
metrics[2].metric("System-use decision", use_action.title())
metrics[3].metric("Historical AMZN close", f"${issuer.reference_price:,.2f}")

committee, corporate_tab, portfolio_tab, evidence_tab = st.tabs(
    ["Committee decision", "Corporate finance", "Portfolio eligibility", "Evidence & validation"]
)

with committee:
    left, right = st.columns([1.45, 1])
    with left:
        st.subheader("Financial action · student-approved")
        st.markdown(f"**{allocation['financial_action']}**")
    with right:
        st.subheader("Committee use · student-approved")
        st.markdown(f"**{use_action.title()}** · {use_reason}")
    attribution = decision_attribution(allocation)
    blocked = [row for row in attribution if not row["clears_gate"]]
    if blocked:
        st.warning("Independent blockers · " + " · ".join(row["decision_area"] for row in blocked))
    else:
        st.info("The modeled case passes eligibility. Sizing and committee-use approval remain separate decisions.")
    st.caption("Student-approved recommendations: 0% new direct AMZN exposure; Revise before committee use. Classroom policies are hypothetical, portfolio holdings are synthetic, and independent human README-only validation remains pending.")
    with st.expander("How to read this decision"):
        st.write("Corporate finance projects annual cash after modeled financing. Portfolio eligibility reads the weakest year against the funding rule, then tests valuation evidence and the portfolio mandate. Evidence & validation shows what still prevents approval of the system.")
    st.markdown("#### Reopen the review only after these checks clear")
    st.table([
        {"Metric": "Minimum projected cash headroom", "Threshold": "≥ $0 over the five modeled fiscal year-ends",
         "Evidence window": "Next quarterly filing and intervening financing disclosures"},
        {"Metric": "Price relative to defensible low valuation", "Threshold": "≤ 80% of low bound",
         "Evidence window": "Decision-date close with valuation updated for the latest filing"},
        {"Metric": "Reserve, issuer exposure and direct stress", "Threshold": "≥ 10% reserve, ≤ 5% direct, ≤ 10% aggregate, ≤ 1% direct stress loss",
         "Evidence window": "Holdings and liquidity verified as of the decision date"},
    ])
    st.write("**Student-approved committee ask.** Maintain 0% new direct AMZN exposure. Keep CapitalGuard in educational analysis while it remains under revision; reconsider only after the documented financial gates and independent system checks clear.")
    st.caption("System-use review trigger: an independent README-only user must reproduce the material base case without coaching; resolve any material discrepancy; then review whether source, valuation and portfolio evidence support the intended use.")
    st.caption("Year-end headroom is conditional on the modeled financing schedule. It cannot establish intra-year liquidity, solvency, or capacity to raise capital.")

with corporate_tab:
    st.subheader("Cash headroom by forecast year")
    chart = pd.DataFrame({
        "Year": [str(row["year"]) for row in annual],
        "Cash headroom ($bn)": [row["cash_headroom"] / 1000 for row in annual],
        "Reserve status": ["Below floor" if row["cash_headroom"] < -1e-6 else "At or above floor" for row in annual],
    })
    bars = alt.Chart(chart).mark_bar(cornerRadiusTopLeft=4, cornerRadiusTopRight=4).encode(
        x=alt.X("Year:O", title="Fiscal year", axis=alt.Axis(labelAngle=0)),
        y=alt.Y("Cash headroom ($bn):Q", title="Ending cash less operating floor ($bn)"),
        color=alt.Color("Reserve status", scale=alt.Scale(
            domain=["At or above floor", "Below floor"], range=["#157A73", "#C15E43"]
        ), legend=alt.Legend(title=None)),
        tooltip=["Year", "Reserve status", alt.Tooltip("Cash headroom ($bn):Q", format=".2f")],
    )
    zero = alt.Chart(pd.DataFrame({"floor": [0]})).mark_rule(color="#64748b").encode(y="floor:Q")
    st.altair_chart((bars + zero).properties(height=270), width="stretch")
    if issuer.accounting_valid:
        st.success("Accounting continuity and both signed FCFF routes reconcile.")
    else:
        st.error("Accounting validation failed.")
    if result["accounting_errors"] or result["funding_errors"]:
        with st.expander("Accounting and funding check details"):
            for item in result["accounting_errors"] + result["funding_errors"]:
                st.write(item)
    annual_table = pd.DataFrame([
        {"FY": r["year"], "Revenue ($bn)": r["sales"]/1000, "Cash capex ($bn)": r["cash_capex"]/1000,
         "Signed FCFF ($bn)": r["signed_fcff"]/1000, "Ending cash ($bn)": r["ending_cash"]/1000,
         "Cash floor ($bn)": r["cash_floor"]/1000, "Cash headroom ($bn)": r["cash_headroom"]/1000,
         "Revolver room ($bn)": r["revolver_headroom"]/1000}
        for r in annual
    ])
    with st.expander("Annual statements and financing sources"):
        st.dataframe(annual_table.round(2), hide_index=True)
        st.dataframe([
            {"FY": r["year"], "Net term debt ($bn)": round(r["net_term_debt"]/1000, 2),
             "Securities sold ($bn)": round(r["securities_sales"]/1000, 2),
             "Revolver draw ($bn)": round(r["revolver_draw"]/1000, 2),
             "Revolver at year-end ($bn)": round(r["revolver_balance"]/1000, 2)}
            for r in annual
        ], hide_index=True)
    st.subheader("Named scenarios at default driver settings")
    scenario_rows = []
    case_drivers = {
        "low": "Slower AWS, lower margin, higher capex",
        "base": "Growth moderates, later capex tapers",
        "high": "Same growth, higher margin, lower capex",
    }
    for case in SCENARIOS:
        case_issuer, _, case_output = corporate(case)
        valuation = case_output["valuation"]
        scenario_rows.append({
            "Case": case.title(), "Minimum headroom ($bn)": round(case_issuer.min_cash_headroom/1000, 2),
            "Funding": "Pass" if case_issuer.funding_feasible else "Breach",
            "Core DCF ($/share)": round(valuation["per_share"], 2) if valuation else None,
            "Causal assumptions": case_drivers[case],
        })
    st.dataframe(scenario_rows, hide_index=True)
    with st.expander("Sensitivity to the cash floor and financing access"):
        st.caption("Policy-floor and funding-source diagnostics for the selected case. These scenarios leave the published DCF reference separate.")
        st.dataframe([
            {"Case": row["case"], "Trough FY": row["trough_year"],
             "Headroom ($bn)": round(row["minimum_headroom_usdm"]/1000, 2),
             "Funding": "Pass" if row["funding_feasible"] else "Breach"}
            for row in financing_sensitivity(active_scenario, drivers)
        ], hide_index=True)
        st.write("The $25bn floor is an analyst liquidity buffer. The model assumes a $15bn revolver with renewal beyond November 2028, retains assumed $25bn FY2027 term financing in the selected case and omits shorter facilities. The tests remove the assumed FY2027 issue, revolver access, and both together. Funding gaps after modeled financing indicate limited flexibility, not a missed payment or a default probability.")
    st.subheader("Valuation evidence")
    valuation = result["valuation"]
    if valuation:
        columns = st.columns(3)
        columns[0].metric("Core DCF subtotal", f"${valuation['per_share']:,.2f}")
        columns[1].metric("WACC", f"{valuation['wacc']:.2%}")
        share = valuation["terminal_dependence"]
        columns[2].metric("Terminal PV / operating EV", f"{share:.1%}" if share is not None else "Unavailable")
        st.write(
            f"Discounted explicit FCFF is ${valuation['pv_explicit']/1000:,.2f}bn. "
            "Negative explicit PV can push terminal PV above total EV. The steady-state reinvestment "
            "transition is favorable and uncertain. Strategic assets and related taxes and claims "
            "lack an independently supported net appraisal."
        )
    else:
        st.error(f"DCF unavailable. {result['valuation_error'] or 'Accounting checks failed.'}")
    peers = model.comps()
    st.dataframe([
        {"Peer": row["ticker"], "P/E reference ($/share)": round(row["pe"], 2),
         "EV/revenue core ($/share)": round(row["ev_revenue"], 2),
         "EV/EBITDA core ($/share)": round(row["ev_ebitda"], 2)}
        for row in peers["implied"]
    ], hide_index=True)
    st.caption("Walmart is retail-heavy and Microsoft is cloud/software-heavy. Periods, growth, margins, investment gains and lease conventions affect comparison. Inherited peer inputs are retained as provisional references. The methods are shown separately and no fair-value band is inferred.")

with portfolio_tab:
    st.subheader("From issuer funding to position size")
    funding_label = "Pass" if allocation["gates"]["Projected corporate funding"] else "Blocked"
    st.markdown(
        f'<div class="cg-bridge"><section><small>Issuer cash headroom</small><b>{headroom_label}</b>'
        f'<small>FY{issuer.min_headroom_year} modeled trough</small></section><span aria-hidden="true">→</span>'
        f'<section><small>Portfolio funding gate</small><b>{funding_label}</b>'
        f'<small>Policy minimum is $0</small></section><span aria-hidden="true">→</span>'
        f'<section><small>Decision ceiling</small><b>{allocation["recommended_direct_ceiling"]:.2%}</b>'
        f'<small>{allocation["illustrative_ceiling"]:.2%} before evidence gates</small></section></div>',
        unsafe_allow_html=True,
    )
    attribution_rows = decision_attribution(allocation)
    blocker_rows = [
        {"Decision area": row["decision_area"], "What to verify before reconsideration": row["reopen_when"]}
        for row in attribution_rows if not row["clears_gate"]
    ]
    if blocker_rows:
        st.table(blocker_rows)
    else:
        st.success("All modeled eligibility areas clear.")
    st.caption("Each listed block can stop a direct purchase. Clearing one leaves the others in force.")
    with st.expander("All decision gates"):
        st.dataframe([{"Decision gate": name, "Verdict": "Pass" if ok else "Blocked"} for name, ok in allocation["gates"].items()],
                     hide_index=True, width="stretch")
    st.write("**Hypothetical mandate.** $100,000, five-year minimum. New direct exposure is funded from the liquid reserve. The broad fund weight stays fixed. All weights are long-only and fully funded.")
    st.dataframe([
        {"Constraint": name, "Room for new direct AMZN": f"{max(0, value):.2%}",
         "Sizing status": "Tightest arithmetic limit" if name in allocation["binding"] else ""}
        for name, value in allocation["limits"].items()
    ], hide_index=True)
    st.write(
        f"At the illustrative {allocation['illustrative_ceiling']:.2%} ceiling, "
        f"aggregate Amazon exposure would be {allocation['at_ceiling']['aggregate_amzn']:.2%}, "
        f"reserve {allocation['at_ceiling']['cash_weight']:.2%}, and direct stress loss "
        f"{allocation['at_ceiling']['direct_stress_loss']:.2%} of the portfolio. "
        f"The baseline already embeds {allocation['indirect_exposure']:.2%} indirect Amazon exposure."
    )
    sweep = []
    for shock in (.20, .30, .40, .50):
        sensitivity = allocate(issuer, replace(snapshot, amzn_stress_loss=shock))
        sweep.append({"Price decline": shock,
                      "Illustrative position limit": sensitivity["illustrative_ceiling"],
                      "Decision ceiling": sensitivity["recommended_direct_ceiling"]})
    stress_frame = pd.DataFrame(sweep)
    st.dataframe(
        stress_frame.map(lambda value: f"{value:.2%}"), hide_index=True,
    )
    st.altair_chart(alt.Chart(stress_frame).mark_line(point=True, color="#157A73").encode(
        x=alt.X("Price decline:Q", axis=alt.Axis(format=".0%"), scale=alt.Scale(zero=False)),
        y=alt.Y("Illustrative position limit:Q", axis=alt.Axis(format=".0%")),
        tooltip=[alt.Tooltip("Price decline:Q", format=".0%"),
                 alt.Tooltip("Illustrative position limit:Q", format=".2%")],
    ).properties(height=180), width="stretch")
    st.caption("Direct stress loss excludes indirect AMZN sensitivity and broader portfolio co-movements. Cash here is a synthetic reserve category. Actual settlement, access and fund look-through require verification.")
    with st.expander("Why retain diversified exposure?"):
        st.write("A broad fund can preserve participation in many issuers while limiting reliance on Amazon’s funding and valuation thesis. It can still hold Amazon, so the fund counts toward the aggregate issuer cap. A direct stake adds concentration and consumes cash reserve. This case does not compare actual funds, projected returns, or whether to sell an existing holding.")
    with st.expander("Project 2 historical comparator"):
        st.write("The October 20, 2026 homebuyer case used a $50,000 five-year down-payment mandate. Its 90% BIL / 10% VT modeled candidate did not clear live implementation review. That mandate and historical vendor snapshots are separate from CapitalGuard.")

with evidence_tab:
    st.subheader("Filing narrative review")
    if source_error:
        st.error(f"Filing evidence unavailable. Committee use remains pending. {source_error}")
    st.write("Review how the quarter-end commitment, in-period cash uses, later OpenAI settlement and debt issuance relate. A guarded output is a source-review input. Your disposition changes the committee workflow.")
    st.markdown(f"[Amazon Form 10-Q]({config.SEC}) · [Purdue GenAI Studio API guide](https://docs.rcac.purdue.edu/services/genai/api/)")
    with st.expander("View dated excerpts and exact prompt"):
        for source in sources.values():
            st.write(f"**{source['id']}** · {source['locator']} · {source['published']}")
            st.text(source["text"])
        st.code(SYSTEM + "\n\n" + prompt(sources), language=None)

    def save_packet(packet):
        st.session_state["review_packet"] = packet
        st.session_state.pop("review_judgments", None)

    if st.button("Request Purdue GenAI Studio review", disabled=not sources):
        try:
            with st.spinner("Reviewing filing narratives…"):
                save_packet(request_review(sources))
            st.rerun()
        except HTTPError as error:
            st.error(f"Purdue returned HTTP {error.code}. Check access/model or use the manual protocol.")
        except (OSError, URLError, ValueError) as error:
            st.error(f"Review unavailable. {error}")

    with st.expander("Manual fallback"):
        st.write("If the API fails, submit the exact system message and prompt above to your approved model. Paste the actual response and identify the tool and model.")
        model_name = st.text_input("Manual tool and model")
        manual = st.text_area("Actual model response")
        if st.button("Validate pasted response", disabled=not sources):
            if model_name.strip() and manual.strip():
                save_packet(record(manual, sources, "Manual prompt and paste", model_name.strip()))
                st.rerun()
            st.warning("Enter the actual response and tool/model before validation.")

    if using_archive:
        st.info("Archived Purdue response: the original API record failed JSON parsing. The unchanged response passed a later local replay. The student dispositions below are recorded separately.")
        for item in judgments.values():
            st.write(f"**{item['student_label']} · {item['source_id']}**")
            st.text(item["notes"])

    if review_packet:
        if valid_review:
            st.success("Schema, citation, cutoff and duplicate-event checks passed. Interpretations require independent review.")
            for event in review_packet["validated"]["events"]:
                ids = ", ".join(observation["source"] for observation in event["observations"])
                st.write(f"**{ids}** · {'Model flagged for review' if event['needs_review'] else 'Model did not flag'}")
                st.text(event["reconciliation"])
                for observation in event["observations"]:
                    st.text(f"{observation['kind']} · {observation['quote']}")
            with st.form("human_review"):
                source_id = st.selectbox("Filing passage checked", list(sources))
                choice = st.radio("Personal disposition", ["Reconcile before use", "Cleared after independent check"])
                notes = st.text_area("State the reported amount, the forecast or bridge line, and your challenge or correction")
                if st.form_submit_button("Record personal disposition"):
                    try:
                        finding = personal_disposition(
                            review_packet, sources, source_id,
                            "reconcile" if choice == "Reconcile before use" else "cleared", notes,
                        )
                        st.session_state["review_judgments"] = {**judgments, finding["event"]: finding}
                    except ValueError as error:
                        st.warning(str(error))
                    else:
                        st.rerun()
        else:
            st.error(f"Guard rejected the response. {review_packet['guard_error']}")
        if judgments:
            for item in judgments.values():
                st.text(f"{item['source_id']} · {item['disposition']} · {item['schedule_line']}")
        st.download_button("Download archived assessment" if using_archive else "Download review record", json.dumps(
            {**review_packet, "personal_dispositions": judgments}, indent=2, ensure_ascii=False,
        ), "capitalguard-review.json", mime="application/json")
    else:
        st.info("Offline mode. No actual model response has been recorded in this session.")

    st.subheader("Deterministic validation")
    benchmark = known_answer()
    st.write(
        f"Published Exxon teaching case · enterprise value USD {benchmark['enterprise_usd_bn']:.2f}bn "
        f"and equity value USD {benchmark['equity_usd_bn']:.2f}bn. "
        "These reconcile to the hand-checked stable-growth calculation."
    )
    st.markdown("[Damodaran, Valuation: Closing Thoughts, slide 5](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/valclose09.pdf#page=3)")
    st.json({**asdict(issuer), "as_of": str(issuer.as_of)}, expanded=False)
    st.download_button("Download deterministic case output", json.dumps(
        visible_output(active_scenario, drivers), default=str, indent=2, allow_nan=False,
    ), "capitalguard-case.json", mime="application/json")
    st.caption("The designated Locked Changed-Input Record and independent README-only cold run require separate evidence.")
