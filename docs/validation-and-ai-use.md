# Validation and AI use — development record

## Executed evidence

The deterministic base output is [visible-output.json](visible-output.json). It reproduces the inherited $39.05 core subtotal and FY2028 minimum cash headroom of −$11,184.33 million. FY2026–30 accounting and signed FCFF routes reconcile. Funding breaches remain visible. The [evidence ledger](evidence-ledger.md) records source definitions, the September 10 cutoff, model conventions, provisional policy and failure priorities.

- **Known answer.** In Aswath Damodaran’s Exxon Mobil classroom case, FCFF is $58bn − $3bn − $1bn = $54bn. The independently calculated stable-growth EV is $54bn × 1.02 ÷ (0.08 − 0.02) = $918bn. Subtract $10bn of debt to obtain $908bn equity. The reused DCF reproduces the case by discounting one explicit year and the subsequent perpetuity. The test tolerance is $0.00000001bn. This checks DCF arithmetic against published inputs and a hand-derived answer. It does not validate Amazon terminal economics. [Published slide 5](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/valclose09.pdf#page=3)
- **Cross-component contradiction.** An explicitly fictional $350–$400 per-share value range clears the margin-of-safety rule at the $251.89 reference. Passing negative corporate cash headroom to the real portfolio function blocks direct allocation, even when the supplied funding status flag says pass. The positive control uses zero headroom and isolated hypothetical verified evidence. These are development cases and do not appraise Amazon.
- **Contract and application.** Automated checks reject mismatched issuer, dates, currency and scale, test portfolio caps and scenario economics, reproduce the frozen output and exercise the Streamlit reset. The first run failed because the UI test selected the first enumerated button. Using the reset button's explicit key resolved the selector issue. [Passing suite](development-tests.txt) · [First run](development-first-failure.txt)
- **Technical launch.** Windows Python 3.13.7 with installed Streamlit 1.66.0, Altair 6.3.0 and pandas 3.0.6. Streamlit served the landing page and health endpoint with HTTP 200. An initial inline launch probe failed on PowerShell argument quoting and succeeded from a temporary Python file. AppTest separately exercised rendering and reset. No fresh dependency installation or human cold run is claimed.
- **AI guard testing.** Authored development payloads test citation integrity, cutoff, duplicate economic events, coverage, packet retention and system-use behavior. The HTTP adapter test substitutes a mock Purdue response. These outputs are test fixtures and do not constitute an actual AI response or challenge.
- **Excerpt verification.** All five curated excerpts matched the archived 10-Q text after line breaks, amount spacing and a page header were normalized. This check verifies transcription and supports the quotation guard. Personal cash-flow interpretation is pending.

## Material AI-use record

On December 5, 2026, OpenAI Codex assisted with the project audit, architecture, financial integration, implementation, evidence selection, development tests and document drafting. The specific model version was not exposed in this work session. Deterministic comparisons in the suite and the published training check constrain those contributions. Andrew Pienkos's personal financial reconciliation and challenge remain pending.

The configured in-app route is Purdue GenAI Studio, with the actual model ID supplied by the API user. A review groups passages, explains cash-versus-commitment distinctions and surfaces possible double counts. Guards validate structure, source coverage, dated availability, exact quoted spans and duplicate economic events. Interpretation still requires a human check against the source and cash schedule. A guarded flag can defer committee review. No AI response changes the filing input ledger or selects trades.

**Actual filing review and human challenge — pending.** Retain the tool/model, UTC timestamp, exact system/user messages, raw response, guard disposition, source check, personal correction or supported acceptance, and effect on committee use. Use the documented manual route if the API fails. Store only reviewed, non-sensitive evidence in the grading bundle. [Purdue API documentation](https://docs.rcac.purdue.edu/services/genai/api/)

## Open evidence

| Item | Status |
|---|---|
| Locked Changed-Input Record | Awaiting the student's AI-off prediction and published GitHub commit. The designated change and run have not occurred. [Protocol](locked-changed-input-workflow.md) |
| README-only independent human cold run | Pending. Record machine, exact commands, elapsed time, first failure, resolution and visible result. Existing development testing does not fulfill this item. |
| Mandate and source sign-off | Student review pending for scenario bounds, cash-use reconciliation, reserve eligibility, look-through, stress severity and valuation threshold. |
| Submission verification | Awaiting final rubric instructions, frozen manifest permalinks, recordings, corrected transcripts, access checks and Brightspace receipt. |
