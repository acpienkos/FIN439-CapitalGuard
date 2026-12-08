# Evidence and data ledger

Development snapshot. Decision cutoff September 10, 2026. All modeled corporate cash schedules use USD millions and fiscal years. All portfolio weights and loss settings use fractions of the hypothetical USD portfolio. The retrospective model incorporates analyst judgments developed after the historical cutoff. It does not reconstruct an investment decision made on that date.

| Material number or claim | Evidence and definition | Open decision risk |
|---|---|---|
| FY2026 cash capex $220bn, FY2027–30 judgment | Inherited capital spending path and Project 1 source record. Later years $230bn / $220bn / $210bn / $200bn. Later capex multiplier does not adjust FY2026. | Actual infrastructure cash intensity and reinvestment transition. |
| H1 acquisition and other investment cash use $39,767m | Amazon Q2 10-Q condensed cash-flow statement, six months ended June 30. See the retained finance input ledger in `coursework/data/`. | Personally verify relationship between broad cash line and the in-period OpenAI amount. |
| Subsequent OpenAI funded amount $21,300m | Q2 10-Q Note 2 and MD&A describe the same remaining settlement. Added once to FY2026 nonoperating investment cash use. | Verify that no earlier amount or remaining commitment is booked twice. |
| Subsequent debt $25,000m | Q2 10-Q Note 5. Subsequent issue paired with cash in the core bridge. Distinct from the modeled FY2027 financing assumption. | Reported issuer amount is principal. The inherited schedule approximates proceeds and does not capture every issuance cost. |
| Cash floor $25,000m | Analyst assumption in the Project 1 legacy register. It is about 29% of reported FY2025 cash and equivalents of $86.81bn and about 2.2 weeks of FY2025 operating expenses after subtracting $41.86bn of PP&E depreciation. | Both are scale anchors. Expenses are an imperfect spend proxy and cash includes amounts that may be geographically or operationally constrained. This is neither a treasury target nor a minimum required to pay creditors. |
| DCF price and comparable references | Project 1 September 10 close and dated peer inputs. Operating leases remain rent, finance leases and facilities financing are treated as debt-like. Peer market dates are aligned, accounting period ends differ. | Vendor close and WACC inputs are inherited references. Verify price lineage, peer filing values, and selection before treating any range as investable. |
| Downside and look-through | Scenario-only one-time 30% AMZN equity decline, 15% liquid reserve, and 85% broad-fund sleeve classified with 4% embedded AMZN exposure. | No actual fund/security holdings, history, performance estimate or settlement claim. |
| Project 2 historical case | The separate October 20, 2026 snapshot covered a $50k homebuyer. Saved memo records 90% BIL / 10% VT as a modeled pass and 0% live authorization. | No data are imported from that later observation window. No restricted raw prices or ALFRED files are distributed. |

[Amazon Q2 Form 10-Q](https://www.sec.gov/Archives/edgar/data/1018724/000101872426000026/amzn-20260630.htm) · [Project 1](https://github.com/acpienkos/Amazon-Report/tree/915ccac/project1) · [Project 2](https://github.com/acpienkos/FIN439-Project-2/tree/76c0c13)

## Reuse and repair

- Project 1 `915ccac` model, config, adapted Lab 10 statements, legacy assumptions and financial-review inputs were copied into `coursework/`. The legacy dependency outside the package was replaced by the bundled statement engine's identical identity calculations. Accounting continuity and invalid noncash balances are now reported even on funding-infeasible paths.
- Preserve signed FCFF, existing operating and funding definitions, known transactions, terminal convention and comparable evidence. Add bounded overlays, explicit reset, and separate accounting and funding states. The core subtotal remains diagnostic regardless of scenario until the full-equity appraisal is supported.
- Reuse Project 2 `76c0c13` portfolio weight validation and weighted arithmetic. Apply its gating approach to a distinct hypothetical mandate. A candidate's direct AMZN allocation is cash-funded, with fixed broad-fund weight. The historical optimization did not include direct AMZN.
- `data/filing_excerpts.json` stores short transcription snippets from Project 1's archived Amazon Q2 filing. Whitespace, page headers and currency/amount line breaks were normalized. The guards compare model quotations against this ledger. The canonical source is the linked filing.

## Bounds and policy rationale

The [student's approval](student-financial-assumptions.md) covers classroom assumptions only. Funding, valuation, then portfolio limits and verified evidence must all clear before a direct position becomes eligible.

- AWS growth ± overlays span −10 to +5 percentage points relative to the named scenario. The inherited AWS slowdown anchors −10 pp. The +5 pp end is an explicitly smaller upside stress. Other businesses retain their inherited revenue paths.
- Gross margin ±1 pp and FY2027–30 capex ±10% use the inherited low/high magnitudes. The range is for causal stress analysis and has no probability calibration. Named scenarios can stack with overlays. For example, the low case's −10 pp AWS shift can combine with a further −10 pp. The app identifies the layers separately.
- A 5% maximum direct position caps single-name risk. At an assumed 30% loss, a 5% position would cost 1.5% of NAV and violate the 1% loss budget. The tighter ceiling is 1% ÷ 30% = 3.33%. It becomes 5% when the assumed shock is 20%, before any other tighter constraint. The stress measures direct Amazon loss, so 10% aggregate issuer exposure could still magnify total issuer-driven losses.
- A 10% aggregate cap and 10% liquid reserve constrain separate risks. An 85% fund sleeve × 4% look-through implies 3.40% indirect exposure; 15% reserve leaves 5 percentage points of spendable cash above its floor. Long-only full funding is checked with portfolio weight validation. For real use, confirm fungibility, settlement and data scope.
- A 20% margin of safety means price ≤ 80% of the low end of a defensible range. With the dated $251.89 reference this requires a low end of at least $314.87 after upward cent rounding. The engine uses unrounded values. Sensitivity and peer references cannot justify that range on their own.
- The five-year horizon is a minimum case for considering direct equity. It cannot guarantee a positive outcome or substitute for loss tolerance. Negative headroom is a portfolio policy veto. Review the cash floor, committed financing assumption, source-dependent headroom and sample stress before adopting the threshold.

## Approved source reconciliation

The [student approved](student-source-reconciliation.md) the $61,067m known full-year model input: $39,767m in the relevant six-month investing cash outflow category plus the separately disclosed $21,300m payment after June 30. Additional second-half activity may be missing. The core equity bridge records the subsequent cash movement once and does not appraise the acquired strategic asset. The unused add-on was removed because of conditional overlap with the private investment category and unresolved asset and obligation measurement.

## Funding robustness and economics

The modeled year-end headroom is ending cash after securities sales and permitted revolver flows less the policy floor. Changing the floor can change the timing of sales and borrowing, so each sensitivity reruns the financing waterfall. The floor is neither a covenant nor a legal insolvency test. Negative headroom can coexist with positive cash. It indicates less liquidity flexibility than this policy demands and can inform the willingness to take equity risk. A default conclusion would require scheduled obligations, accessible liquidity, covenant and collateral analysis, refinancing availability, and maturity-specific forecasts.

| Development diagnostic at base operating assumptions | Lowest headroom | Trough |
|---|---:|---|
| $25bn cash floor and modeled financing | −$11.18bn | FY2028 |
| $15bn cash floor | −$1.18bn | FY2028 |
| $35bn cash floor | −$21.35bn | FY2028 |
| Without assumed $25bn FY2027 net term issuance | −$35.74bn | FY2028 |
| Without modeled revolver draws | −$26.18bn | FY2028 |
| Without assumed FY2027 term issuance or modeled revolver draws | −$50.44bn | FY2028 |

The base schedule takes FY2026 net term debt of $89.246bn, using the $64.246bn cash-flow proxy and the subsequent $25.0bn notes. The FY2027 $25bn net issue is assumed and years after FY2027 assume net debt stays flat, implicitly rolling maturities. The base forces securities sales first at carrying value and includes at most $15bn of revolver balances, assuming renewal past the credit agreement's November 2028 maturity. The archived Q2 filing, Note 5, also identifies a $5bn short-term line maturing October 2026 and a $17.5bn single-draw term loan with a September 30, 2026 draw deadline. The model excludes them as persistent forecast funding and does not establish whether they were ultimately utilized. The case does not model covenants, refinancing spreads by maturity, every fee or local cash restrictions.

Low combines slower AWS monetization, margin pressure and elevated infrastructure outlays. Base assumes installed capacity begins paying off as subsequent capex normalizes. High combines better margins and lower future capex while preserving sales growth. That is a favorable efficiency hypothesis, not a demonstrated operating commitment. It clears the cash floor with zero trough cushion to the model's tolerance. Scenarios hold the financing schedule fixed to isolate the operating differences. The funding diagnostics remove each assumed source separately and both together, while retaining FY2026 financing. The combined sensitivity is a model rerun and need not equal the sum of the standalone impacts.

The diagnostic DCF uses an inherited date and a prorated stub, sustained positive terminal operating cash, and an assumed normalization of reinvestment. Because discounted explicit FCFF is negative, the ratio of terminal PV to positive enterprise value exceeds 100%. It is a concentration diagnostic. The peer comparisons apply different businesses' multiples to Amazon. A narrower peer result would still need period, growth, risk, lease and strategic-asset adjustments before it could define an investable range.

## Priority failure budget

| Priority | Failure | Evidence and response |
|---|---|---|
| 1 | Cash use or debt issuance double-counted, omitted, or admitted at the wrong date. | Personally reconcile Q2 and subsequent items to the forecast and bridge. Stop or revise if the disposition is unresolved. |
| 2 | Valuation subtotal promoted to investable equity value. | Reconcile signed FCFF and terminal reinvestment, compare peers on definitions, and withhold a positive position when a supported range is absent. |
| 3 | Portfolio scope, inputs or dated contract are wrong. | Reject entity/date/currency/unit mismatches. Independently verify actual reserve availability, holdings and stress assumptions before sizing a position. |

## Video links and transcript provenance

- [Video 1 — Building with AI](https://youtu.be/pHQtCYyt7n0), 5:59; transcript: `transcript-video-1.txt`.
- [Video 2 – Technical Walkthrough](https://youtu.be/OPAy9S3k8Uw), 9:50; transcript: `transcript-video-2.txt`.
- [Video 3 – Investment Committee Presentation](https://youtu.be/OfsWtj6UYyU), 6:38; transcript: `transcript-video-3.txt`.

The student supplied script-derived transcript PDFs and confirms reading each script word for word. Their exact text is preserved in the plain-text files with that provenance note. Anonymous watch-page requests returned HTTP 200 and YouTube player metadata advertised English auto-generated captions; player metadata reports the initial state as OFF_RECOMMENDED. This does not prove signed-out playback, a visible webcam or live application, or corrected caption accuracy. No segment indices were present in the supplied transcript PDFs. The student must complete those manual checks before the manifest is final.
