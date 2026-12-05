"""Ordinary development checks. No designated locked experiment."""
import json
import os
import unittest
from dataclasses import replace
from datetime import timedelta
from io import BytesIO
from unittest.mock import patch

from coursework import model
from evidence_review import ENDPOINT, load_excerpts, record, request_review, validate
from finance import AS_OF, Drivers, ROOT, allocate, corporate, known_answer, load_snapshot, system_review, visible_output


def guard_fixture(sources):
    """Authored test data only, intentionally separate from actual review evidence."""
    groups = {}
    kinds = {
        "OPENAI_TERMS": "commitment", "OPENAI_Q2": "in_period_payment",
        "OPENAI_SETTLEMENT": "post_period_payment", "OPENAI_MDA": "post_period_payment",
        "ISSUANCE": "financing_issuance",
    }
    for key, source in sources.items():
        event = groups.setdefault(source["event"], {
            "observations": [], "needs_review": True,
            "reconciliation": "Verify the cash timing against the funding schedule and avoid booking a repeated event.",
        })
        event["observations"].append({"source": key, "quote": source["text"], "kind": kinds[key]})
    return {"events": list(groups.values())}


class FinancialTests(unittest.TestCase):
    def test_inherited_base_reconciliation(self):
        issuer, annual, result = corporate()
        self.assertAlmostEqual(issuer.min_cash_headroom, -11184.33148894611, places=6)
        self.assertEqual(issuer.min_headroom_year, 2028)
        self.assertTrue(issuer.accounting_valid)
        self.assertFalse(issuer.funding_feasible)
        self.assertAlmostEqual(result["valuation"]["per_share"], 39.045021524942285, places=9)
        self.assertGreater(result["valuation"]["terminal_dependence"], 1)
        self.assertEqual(result["inputs"]["nonoperating_investments"][0], 61067)
        self.assertTrue(all(abs(row["fcff_gap"]) < 1e-6 for row in annual))

    def test_three_named_scenarios_are_causal(self):
        low, low_path, _ = corporate("low")
        base, base_path, _ = corporate("base")
        high, high_path, _ = corporate("high")
        self.assertLess(low.min_cash_headroom, base.min_cash_headroom)
        self.assertLess(base.min_cash_headroom, high.min_cash_headroom)
        self.assertEqual([low.funding_feasible, base.funding_feasible, high.funding_feasible], [False, False, True])
        self.assertEqual({path[0]["cash_capex"] for path in (low_path, base_path, high_path)}, {220000})
        self.assertGreater(low_path[1]["cash_capex"], base_path[1]["cash_capex"])
        self.assertLess(low_path[1]["aws_sales"], base_path[1]["aws_sales"])
        self.assertGreater(high_path[1]["gross_margin"], base_path[1]["gross_margin"])

    def test_independent_continuity_when_funding_fails(self):
        inputs, rows = model.forecast()
        rows[-1]["opening"]["cash"] += 1
        result = model.diagnose(rows, inputs)
        self.assertFalse(result["accounting_valid"])
        self.assertFalse(result["funding_feasible"])
        self.assertTrue(any("continuity" in error for error in result["accounting_errors"]))

    def test_published_exxon_case_and_bad_terminal(self):
        result = known_answer()
        self.assertEqual(result["fcff_usd_bn"], 54)
        self.assertAlmostEqual(result["enterprise_usd_bn"], 918, places=8)
        self.assertAlmostEqual(result["equity_usd_bn"], 908, places=8)
        with self.assertRaises(ValueError):
            model.dcf([54], .02, .02, 55)

    def test_contract_refuses_dates_and_units(self):
        issuer, _, _ = corporate()
        snapshot = load_snapshot()
        for bad in (replace(issuer, headroom_unit="USD"), replace(issuer, currency="EUR"),
                    replace(issuer, issuer="OTHER"), replace(issuer, model_version="unknown")):
            with self.subTest(bad=bad), self.assertRaisesRegex(ValueError, "contract mismatch"):
                allocate(bad, snapshot)
        with self.assertRaisesRegex(ValueError, "contract mismatch"):
            allocate(issuer, replace(snapshot, as_of=AS_OF + timedelta(days=1)))

    def test_contradiction_attractive_value_but_funding_breach(self):
        issuer, _, _ = corporate()
        snapshot = replace(load_snapshot(), evidence_type="verified")  # Isolates the funding gate.
        contradiction = replace(issuer, defensible_range_usd_per_share=(350, 400), funding_feasible=True)
        blocked = allocate(contradiction, snapshot)
        self.assertTrue(blocked["gates"]["Defensible range and margin of safety"])
        self.assertFalse(blocked["gates"]["Projected corporate funding"])
        self.assertEqual(blocked["recommended_direct_ceiling"], 0)
        control = allocate(replace(contradiction, min_cash_headroom=0), snapshot)
        self.assertTrue(control["eligible"])
        self.assertAlmostEqual(control["recommended_direct_ceiling"], .01/.30)

    def test_margin_of_safety_boundary(self):
        issuer, _, _ = corporate("high")
        issuer = replace(issuer, reference_price=80, defensible_range_usd_per_share=(100, 120))
        self.assertTrue(allocate(issuer, load_snapshot())["gates"]["Defensible range and margin of safety"])
        issuer = replace(issuer, reference_price=80.01)
        self.assertFalse(allocate(issuer, load_snapshot())["gates"]["Defensible range and margin of safety"])

    def test_policy_math_and_fixture_never_authorizes(self):
        issuer, _, _ = corporate("high")
        issuer = replace(issuer, defensible_range_usd_per_share=(350, 400))
        snapshot = load_snapshot()
        result = allocate(issuer, snapshot)
        self.assertAlmostEqual(result["indirect_exposure"], .034)
        self.assertAlmostEqual(result["at_ceiling"]["direct_stress_loss"], .01)
        self.assertAlmostEqual(result["at_ceiling"]["cash_weight"], .15 - .01/.30)
        self.assertAlmostEqual(result["at_ceiling"]["aggregate_amzn"], .034 + .01/.30)
        self.assertEqual(result["binding"], ["Direct issuer stress loss budget"])
        self.assertEqual(result["recommended_direct_ceiling"], 0)

    def test_bounds_refuse_nonfinite_or_outside_controls(self):
        for value in (float("nan"), True, 6):
            with self.subTest(value=value), self.assertRaises(ValueError):
                Drivers(aws_growth_pp=value)

    def test_published_output_matches_recomputation(self):
        frozen = json.loads((ROOT / "docs/visible-output.json").read_text(encoding="utf-8"))
        self.assertEqual(frozen, json.loads(json.dumps(visible_output(), default=str)))


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.sources = load_excerpts()
        self.fixture = guard_fixture(self.sources)

    def test_structure_exact_source_and_required_coverage(self):
        self.assertEqual(validate(json.dumps(self.fixture), self.sources), self.fixture)
        for raw in ("[]", "garbage", '{"events":[]}', '{"events":[null]}'):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                validate(raw, self.sources)
        self.fixture["events"][0]["observations"][0]["quote"] = "A fabricated filing sentence"
        with self.assertRaisesRegex(ValueError, "Quotation"):
            validate(json.dumps(self.fixture), self.sources)

    def test_rejects_repeated_economic_event_and_future_source(self):
        first = self.fixture["events"][0]
        duplicated_event = {**first, "observations": [first["observations"].pop()]}
        self.fixture["events"].append(duplicated_event)
        with self.assertRaisesRegex(ValueError, "duplicated"):
            validate(json.dumps(self.fixture), self.sources)
        self.sources["ISSUANCE"]["published"] = (AS_OF + timedelta(days=1)).isoformat()
        with self.assertRaisesRegex(ValueError, "postdates"):
            validate(json.dumps(guard_fixture(self.sources)), self.sources)

    def test_packet_keeps_actual_payload_even_if_invalid(self):
        packet = record("invalid test fixture", self.sources, "test", "test")
        self.assertIsNone(packet["validated"])
        self.assertIsNotNone(packet["guard_error"])
        self.assertEqual(packet["raw_response"], "invalid test fixture")
        self.assertIn("OPENAI_TERMS", packet["prompt"])

    def test_genai_http_adapter_uses_documented_endpoint_and_shared_guard(self):
        raw = json.dumps(self.fixture)
        data = {"model": "test-hosted", "choices": [{"message": {"content": raw}}]}
        with patch.dict(os.environ, {"GENAI_API_KEY": "test-only", "GENAI_MODEL": "test-hosted"}):
            with patch("evidence_review.build_opener") as opener:
                opener.return_value.open.return_value = BytesIO(json.dumps(data).encode())
                packet = request_review(self.sources)
        request = opener.return_value.open.call_args.args[0]
        self.assertEqual(request.full_url, ENDPOINT)
        self.assertEqual(request.get_header("Authorization"), "Bearer test-only")
        self.assertEqual(packet["validated"], self.fixture)
        self.assertNotIn("test-only", json.dumps(packet))

    def test_ai_flag_advances_or_defers_review_only(self):
        self.assertEqual(system_review()[0], "REVISE")
        self.assertEqual(system_review(True, model_flag=True)[0], "DEFER")
        self.assertEqual(system_review(True, "reconcile")[0], "DEFER")
        self.assertEqual(system_review(True, "cleared", model_flag=True)[0], "REVISE")


class DashboardTests(unittest.TestCase):
    def test_app_interaction_reset_and_visible_decision(self):
        from streamlit.testing.v1 import AppTest

        app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=60).run()
        self.assertFalse(app.exception)
        original = app.metric[0].value
        self.assertEqual(original, "−$11.18bn")
        self.assertEqual(app.metric[1].value, "0.00%")
        # Named scenario navigation is a development check, not the locked test.
        app.selectbox(key="scenario").select("high").run()
        self.assertFalse(app.exception)
        self.assertNotEqual(app.metric[0].value, original)
        app.button(key="reset_base").click().run()
        self.assertFalse(app.exception)
        self.assertEqual(app.metric[0].value, original)
        self.assertTrue(all(widget.value == 0 for widget in app.slider))


if __name__ == "__main__":
    unittest.main(verbosity=2)
