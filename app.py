"""CapitalGuard committee workspace."""
import json
from dataclasses import asdict, replace
from urllib.error import HTTPError, URLError

import altair as alt
import pandas as pd
import streamlit as st

from coursework import config, model
from evidence_review import SYSTEM, load_excerpts, prompt, record, request_review
from finance import BOUNDS, SCENARIOS, Drivers, allocate, corporate, known_answer, load_snapshot, system_review, visible_output

st.set_page_config(page_title="CapitalGuard | Committee Review", page_icon="CG", layout="wide")

st.markdown("""
<style>
[data-testid="stAppViewContainer"] .block-container {max-width: 1240px; padding-top: 2.6rem}
[data-testid="stMetric"] {padding: 14px 18px; border: 1px solid #d7dee8; border-radius: 12px}
[data-testid="stMetricValue"] {font-variant-numeric: tabular-nums}
[data-testid="stSidebar"] {border-right: 1px solid #d7dee8}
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
    sources = load_excerpts()
except (OSError, TypeError, ValueError, KeyError) as error:
    st.error(f"Decision withheld because input validation failed. {error}")
    st.stop()

review_packet = st.session_state.get("review_packet")
valid_review = bool(review_packet and review_packet["validated"] is not None)
judgment = st.session_state.get("review_judgment")
use_action, use_reason = system_review(
    valid_review,
    judgment["disposition"] if valid_review and judgment else None,
    model_flag=valid_review and any(item["needs_review"] for item in review_packet["validated"]["events"]),
)

st.caption(f"AMZN · {issuer.as_of:%B %d, %Y} historical cutoff · {active_scenario.title()} scenario · USD")
st.warning("Portfolio demonstration uses synthetic holdings and a synthetic stress. It supports no live allocation.")
metrics = st.columns(4)
headroom_label = f"${abs(issuer.min_cash_headroom) / 1000:,.2f}bn"
if issuer.min_cash_headroom < 0:
    headroom_label = "−" + headroom_label
metrics[0].metric("Minimum cash headroom", headroom_label, f"FY{issuer.min_headroom_year}", delta_color="off")
metrics[1].metric("Direct allocation ceiling", f"{allocation['recommended_direct_ceiling']:.2%}")
metrics[2].metric("System-use decision", use_action.title())
metrics[3].metric("Reference AMZN price", f"${issuer.reference_price:,.2f}")

committee, corporate_tab, portfolio_tab, evidence_tab = st.tabs(
    ["Committee decision", "Corporate finance", "Portfolio eligibility", "Evidence & validation"]
)

with committee:
    st.subheader(allocation["financial_action"])
    if issuer.funding_feasible:
        st.info("This modeled funding path clears its floor. A positive direct position also requires a defensible valuation range and verified portfolio evidence.")
    else:
        st.warning("The selected path breaches modeled funding limits. Its core DCF is diagnostic.")
    st.write(f"**Committee use — {use_action.title()}.** {use_reason}")
    st.write(
        "**Review trigger.** Reconcile financing and investment cash uses at the next quarterly disclosure. "
        "Reopen only after minimum projected headroom across the approved forecast is at least $0, "
        "the price is at least 20% below the defensible low valuation bound, and updated portfolio "
        "exposure, liquidity and stress limits pass."
    )
    st.write("**Committee ask.** Keep direct exposure at zero for this case. Authorize evidence gathering and model validation.")
    st.caption("Year-end headroom is conditional on the modeled financing schedule. It cannot establish intra-year liquidity, solvency, or capacity to raise capital.")

with corporate_tab:
    st.subheader("Cash headroom by forecast year")
    chart = pd.DataFrame({
        "Year": [str(row["year"]) for row in annual],
        "Cash headroom ($bn)": [row["cash_headroom"] / 1000 for row in annual],
        "Reserve status": ["Below floor" if row["cash_headroom"] < -1e-6 else "At or above floor" for row in annual],
    })
    bars = alt.Chart(chart).mark_bar(cornerRadiusTopLeft=4, cornerRadiusTopRight=4).encode(
        x=alt.X("Year:O", title="Fiscal year"),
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
    for item in result["accounting_errors"] + result["funding_errors"]:
        st.write(item)
    annual_table = pd.DataFrame([
        {"FY": r["year"], "Revenue ($bn)": r["sales"]/1000, "Cash capex ($bn)": r["cash_capex"]/1000,
         "Signed FCFF ($bn)": r["signed_fcff"]/1000, "Ending cash ($bn)": r["ending_cash"]/1000,
         "Cash floor ($bn)": r["cash_floor"]/1000, "Cash headroom ($bn)": r["cash_headroom"]/1000,
         "Revolver room ($bn)": r["revolver_headroom"]/1000}
        for r in annual
    ])
    st.dataframe(annual_table.round(2), hide_index=True)
    st.subheader("Named scenarios at default driver settings")
    scenario_rows = []
    for case in SCENARIOS:
        case_issuer, _, case_output = corporate(case)
        valuation = case_output["valuation"]
        scenario_rows.append({
            "Case": case.title(), "Minimum headroom ($bn)": round(case_issuer.min_cash_headroom/1000, 2),
            "Funding": "Pass" if case_issuer.funding_feasible else "Breach",
            "Core DCF ($/share)": round(valuation["per_share"], 2) if valuation else None,
            "Causal assumptions": case_output["reason"],
        })
    st.dataframe(scenario_rows, hide_index=True)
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
    st.write(
        f"The corporate engine passes {headroom_label} of FY{issuer.min_headroom_year} minimum headroom "
        "to the portfolio engine using a dated contract denominated in USD millions. "
        "Negative headroom blocks direct eligibility even if valuation looks favorable."
    )
    st.table([{"Decision gate": name, "Verdict": "Pass" if ok else "Blocked"} for name, ok in allocation["gates"].items()])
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
    with st.expander("Project 2 historical comparator"):
        st.write("The October 20, 2026 homebuyer case used a $50,000 five-year down-payment mandate. Its 90% BIL / 10% VT modeled candidate did not clear live implementation review. That mandate and historical vendor snapshots are separate from CapitalGuard.")

with evidence_tab:
    st.subheader("Filing narrative review")
    st.write("Review how the quarter-end commitment, in-period cash uses, later OpenAI settlement and debt issuance relate. A guarded output is a source-review input. Your disposition changes the committee workflow.")
    st.markdown(f"[Amazon Form 10-Q]({config.SEC}) · [Purdue GenAI Studio API guide](https://docs.rcac.purdue.edu/services/genai/api/)")
    with st.expander("View dated excerpts and exact prompt"):
        for source in sources.values():
            st.write(f"**{source['id']}** · {source['locator']} · {source['published']}")
            st.text(source["text"])
        st.code(SYSTEM + "\n\n" + prompt(sources), language=None)

    def save_packet(packet):
        st.session_state["review_packet"] = packet
        st.session_state.pop("review_judgment", None)

    if st.button("Request Purdue GenAI Studio review"):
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
        if st.button("Validate pasted response"):
            if model_name.strip() and manual.strip():
                save_packet(record(manual, sources, "Manual prompt and paste", model_name.strip()))
                st.rerun()
            st.warning("Enter the actual response and tool/model before validation.")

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
                choice = st.radio("Personal disposition", ["Reconcile before use", "Cleared after independent check"])
                notes = st.text_area("Source locator, your challenge or correction, and how you verified it")
                if st.form_submit_button("Record personal disposition"):
                    if len(notes.strip()) < 20:
                        st.warning("Record a substantive source check before the disposition.")
                    else:
                        st.session_state["review_judgment"] = {
                            "disposition": "reconcile" if choice == "Reconcile before use" else "cleared",
                            "notes": notes.strip(),
                        }
                        st.rerun()
        else:
            st.error(f"Guard rejected the response. {review_packet['guard_error']}")
        st.download_button("Download review record", json.dumps(
            {**review_packet, "personal_disposition": judgment}, indent=2, ensure_ascii=False,
        ), "capitalguard-review.json", mime="application/json")
    else:
        st.info("Offline mode. No actual model response has been recorded in this session.")

    st.subheader("Deterministic validation")
    benchmark = known_answer()
    st.write(
        f"Published Exxon teaching case · enterprise value ${benchmark['enterprise_usd_bn']:.2f}bn "
        f"and equity value ${benchmark['equity_usd_bn']:.2f}bn. "
        "These reconcile to the hand-checked stable-growth calculation."
    )
    st.markdown("[Damodaran, Valuation: Closing Thoughts, slide 5](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/valclose09.pdf#page=3)")
    st.json({**asdict(issuer), "as_of": str(issuer.as_of)}, expanded=False)
    st.download_button("Download deterministic case output", json.dumps(
        visible_output(active_scenario, drivers), default=str, indent=2, allow_nan=False,
    ), "capitalguard-case.json", mime="application/json")
    st.caption("The designated Locked Changed-Input Record and independent README-only cold run require separate evidence.")
