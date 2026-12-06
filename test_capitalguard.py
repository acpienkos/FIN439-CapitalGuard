"""Ordinary development checks. No designated locked experiment."""
import json
import os
import unittest
from dataclasses import replace
from datetime import timedelta
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.error import HTTPError
from unittest.mock import patch

from coursework import model
from evidence_review import ENDPOINT, aggregate_disposition, load_excerpts, personal_disposition, record, request_review, validate
from finance import AS_OF, Drivers, ROOT, allocate, corporate, decision_attribution, financing_sensitivity, known_answer, load_snapshot, system_review, visible_output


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

    def test_decision_attribution_identifies_independent_actual_evidence_blocks(self):
        issuer, _, _ = corporate()
        snapshot = load_snapshot()
        def blocked_areas(case):
            allocation = allocate(case, snapshot)
            return [row["decision_area"] for row in decision_attribution(allocation) if not row["clears_gate"]]

        self.assertEqual(blocked_areas(issuer), ["Issuer funding", "Valuation", "Portfolio evidence"])
        funded = replace(issuer, min_cash_headroom=0, funding_feasible=True)
        self.assertEqual(blocked_areas(funded), ["Valuation", "Portfolio evidence"])
        self.assertEqual(allocate(funded, snapshot)["recommended_direct_ceiling"], 0)

    def test_core_bridge_refuses_unreconciled_strategic_assets(self):
        from coursework import config, model
        _, _, output = corporate()
        valuation = output["valuation"]
        flagged = {**config.BRIDGE, "nonoperating_assets": 21300}
        with self.assertRaisesRegex(ValueError, "Unsupported strategic asset"):
            model.equity_bridge(valuation["enterprise_value"], flagged)
        self.assertEqual(model.equity_bridge(valuation["enterprise_value"])["per_share"], valuation["per_share"])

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


class StressAndInputTests(unittest.TestCase):
    def test_cash_floor_and_financing_dependence(self):
        selected, low_floor, high_floor, no_issue, no_revolver, neither = financing_sensitivity()
        self.assertAlmostEqual(selected["minimum_headroom_usdm"], -11184.33148894611)
        self.assertGreater(low_floor["minimum_headroom_usdm"], selected["minimum_headroom_usdm"])
        self.assertLess(high_floor["minimum_headroom_usdm"], selected["minimum_headroom_usdm"])
        self.assertLess(no_issue["minimum_headroom_usdm"], selected["minimum_headroom_usdm"])
        self.assertAlmostEqual(no_revolver["minimum_headroom_usdm"] - selected["minimum_headroom_usdm"], -15000)
        self.assertLess(neither["minimum_headroom_usdm"], no_issue["minimum_headroom_usdm"])
        self.assertLess(neither["minimum_headroom_usdm"], no_revolver["minimum_headroom_usdm"])
        self.assertFalse(neither["funding_feasible"])
        self.assertTrue(all(row["accounting_valid"] for row in
                            (selected, low_floor, high_floor, no_issue, no_revolver, neither)))

    def test_stacked_driver_extremes_remain_accounting_valid(self):
        for case in ("low", "base", "high"):
            for drivers in (Drivers(-10, -1, 10), Drivers(5, 1, -10)):
                with self.subTest(case=case, drivers=drivers):
                    issuer, annual, _ = corporate(case, drivers)
                    self.assertTrue(issuer.accounting_valid)
                    self.assertEqual(annual[0]["cash_capex"], 220000)
                    self.assertTrue(all(abs(row["fcff_gap"]) < 1e-6 for row in annual))

    def test_preexisting_liquidity_or_issuer_breach(self):
        issuer, _, _ = corporate()
        snapshot = load_snapshot()
        self.assertFalse(allocate(issuer, replace(snapshot, cash_weight=.09))["gates"]["Existing liquid reserve meets floor"])
        high_lookthrough = allocate(issuer, replace(snapshot, fund_amzn_weight=.2))
        self.assertFalse(high_lookthrough["gates"]["Existing aggregate issuer exposure within cap"])
        self.assertEqual(high_lookthrough["illustrative_ceiling"], 0)
        cash_binding = allocate(issuer, replace(snapshot, cash_weight=.11))
        self.assertIn("Cash reserve headroom", cash_binding["binding"])
        self.assertAlmostEqual(cash_binding["illustrative_ceiling"], .01)

    def test_wrong_types_and_out_of_bounds_numbers(self):
        issuer, _, _ = corporate()
        snapshot = load_snapshot()
        for bad in (replace(snapshot, cash_weight=True), replace(snapshot, horizon_years=-1),
                    replace(snapshot, amzn_stress_loss=0), replace(snapshot, balance=float("inf"))):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                allocate(issuer, bad)
        for bad in (replace(issuer, accounting_valid="yes"), replace(issuer, min_cash_headroom=True),
                    replace(issuer, defensible_range_usd_per_share=(42,))):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                allocate(bad, snapshot)

    def test_invalid_timing_and_nonpositive_ev(self):
        with self.assertRaises(ValueError):
            model.dcf([54], .08, .02, 55, [])
        with self.assertRaises(ValueError):
            model.dcf([54, 55], .08, .02, 56, [1, 1])
        self.assertIsNone(model.dcf([-1000], .08, .02, 1)["terminal_dependence"])

    def test_missing_malformed_and_future_data(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "bad.json"
            with self.assertRaises(FileNotFoundError):
                load_snapshot(path)
            with self.assertRaises(FileNotFoundError):
                load_excerpts(path)
            for body in ("null", "[]", '{"as_of":"invalid"}'):
                path.write_text(body, encoding="utf-8")
                with self.assertRaises(ValueError):
                    load_snapshot(path)
                with self.assertRaises(ValueError):
                    load_excerpts(path)
            catalog = list(load_excerpts().values())
            catalog[0]["published"] = (AS_OF + timedelta(days=1)).isoformat()
            path.write_text(json.dumps(catalog), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Future source"):
                load_excerpts(path)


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

    def test_admitted_finding_changes_review_state_without_allocation_override(self):
        issuer, _, _ = corporate()
        allocation = allocate(issuer, load_snapshot())
        raw = json.dumps(self.fixture)
        manual = record(raw, self.sources, "test manual route", "development fixture")
        reviewed = personal_disposition(
            manual, self.sources, "OPENAI_SETTLEMENT", "reconcile",
            "Payment classification requires a source-to-cash-flow reconciliation.",
        )
        self.assertEqual(system_review(True, reviewed["disposition"])[0], "DEFER")
        self.assertIn("investment cash use", reviewed["schedule_line"])
        self.assertEqual(system_review(True, "cleared")[0], "REVISE")
        self.assertEqual(allocate(issuer, load_snapshot()), allocation)
        false = record('{"events":[]}', self.sources, "test manual route", "development fixture")
        with self.assertRaisesRegex(ValueError, "guarded"):
            personal_disposition(false, self.sources, "OPENAI_SETTLEMENT", "cleared",
                                 "A fixture cannot satisfy the cited evidence check.")

    def test_each_flag_requires_its_own_disposition(self):
        packet = record(json.dumps(self.fixture), self.sources, "test manual", "fixture")
        first = {"openai_commitment": {"disposition": "cleared"}}
        self.assertIsNone(aggregate_disposition(packet, self.sources, first))
        both = {**first, "july_debt": {"disposition": "cleared"}}
        self.assertEqual(aggregate_disposition(packet, self.sources, both), "cleared")
        both["july_debt"]["disposition"] = "reconcile"
        self.assertEqual(aggregate_disposition(packet, self.sources, both), "reconcile")

    def test_single_json_fence_preserves_raw_response_and_checks(self):
        plain = json.dumps(self.fixture)
        fenced = " ```json\r\n" + plain + "\r\n``` "
        admitted = record(fenced, self.sources, "test manual route", "development fixture")
        self.assertEqual(admitted["raw_response"], fenced)
        self.assertEqual(admitted["validated"], self.fixture)
        with self.assertRaises(ValueError):
            validate("Here is the response:\n" + fenced, self.sources)
        with self.assertRaisesRegex(ValueError, "Duplicate JSON field"):
            validate('```json\n{"events":[],"events":[]}\n```', self.sources)

    def test_archived_second_response_and_approved_dispositions(self):
        import hashlib
        directory = ROOT / "docs" / "evidence"
        for index in (1, 2):
            original = (directory / f"purdue-original-{index}.json").read_bytes()
            replay = json.loads((directory / f"purdue-replay-{index}.json").read_text(encoding="utf-8"))
            self.assertEqual(hashlib.sha256(original).hexdigest(), replay["sha256"])
            self.assertIsNone(json.loads(original)["validated"])
        packet = json.loads((directory / "purdue-original-2.json").read_text(encoding="utf-8"))
        packet["validated"] = validate(packet["raw_response"], self.sources)
        assessment = json.loads((directory / "purdue-student-assessment.json").read_text(encoding="utf-8"))
        disposition = aggregate_disposition(packet, self.sources, assessment["personal_dispositions"])
        self.assertEqual(disposition, "cleared")
        self.assertEqual(system_review(True, disposition)[0], "REVISE")

    def test_fence_does_not_bypass_economic_event_guard(self):
        events = self.fixture["events"]
        events[0]["observations"].extend(events.pop()["observations"])
        fenced = "```json\n" + json.dumps(self.fixture) + "\n```"
        with self.assertRaisesRegex(ValueError, "Merged unrelated events"):
            validate(fenced, self.sources)

    def test_duplicate_keys_and_unsupported_timing(self):
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            validate('{"events":[],"events":[]}', self.sources)
        self.fixture["events"][0]["observations"][0]["kind"] = "post_period_payment"
        with self.assertRaisesRegex(ValueError, "cash-timing"):
            validate(json.dumps(self.fixture), self.sources)

    def test_api_failure_and_fallback_validation(self):
        with patch.dict(os.environ, {"GENAI_API_KEY": "", "GENAI_MODEL": ""}):
            with self.assertRaisesRegex(ValueError, "GENAI_API_KEY"):
                request_review(self.sources)
        with patch.dict(os.environ, {"GENAI_API_KEY": "test-only", "GENAI_MODEL": "fixture"}):
            with patch("evidence_review.build_opener") as opener:
                opener.return_value.open.side_effect = HTTPError(ENDPOINT, 503, "fixture unavailable", {}, None)
                with self.assertRaises(HTTPError):
                    request_review(self.sources)
        self.assertIsNotNone(record(json.dumps(self.fixture), self.sources, "test manual", "fixture")["validated"])

    def test_ai_flag_advances_or_defers_review_only(self):
        self.assertEqual(system_review()[0], "REVISE")
        self.assertEqual(system_review(True, model_flag=True)[0], "DEFER")
        self.assertEqual(system_review(True, "reconcile")[0], "DEFER")
        self.assertEqual(system_review(True, "cleared", model_flag=True)[0], "REVISE")


class SubmissionPreflightTests(unittest.TestCase):
    def test_required_repository_and_frozen_links(self):
        from tools.check_submission import acceptable_link
        root = "https://github.com/acpienkos/FIN439-CapitalGuard"
        self.assertTrue(acceptable_link("Repository", root))
        self.assertTrue(acceptable_link("Decision memo", f"{root}/blob/{'a' * 40}/docs/decision-memo.md"))
        self.assertFalse(acceptable_link("Decision memo", f"{root}/blob/main/docs/decision-memo.md"))
        self.assertFalse(acceptable_link("Repository", root + "?token=test"))
        self.assertFalse(acceptable_link("Repository", root.replace("github.com", "example.com")))

    def test_video_links_and_actual_duration_format(self):
        from tools.check_submission import acceptable_link, elapsed_seconds
        self.assertTrue(acceptable_link("Video 1", "https://youtu.be/abcdefgh123"))
        self.assertTrue(acceptable_link("Video 2", "https://www.youtube.com/watch?v=abcdefgh123"))
        self.assertFalse(acceptable_link("Video 3", "https://www.youtube.com/watch?v=abcdefgh123&extra=1"))
        self.assertEqual(elapsed_seconds("6:00"), 360)
        self.assertIsNone(elapsed_seconds("Max 6:00"))
        self.assertIsNone(elapsed_seconds("6:60"))

    def test_manifest_uses_the_complete_official_shape(self):
        import csv
        from tools.check_submission import MANIFEST_ROWS
        with (ROOT / "docs/submission-manifest.csv").open(encoding="utf-8", newline="") as source:
            self.assertEqual(tuple(row["item"] for row in csv.DictReader(source)), MANIFEST_ROWS)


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
