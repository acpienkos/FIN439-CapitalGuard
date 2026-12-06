# Validation and AI use — development record

## Executed evidence

The deterministic base output is [visible-output.json](visible-output.json). It reproduces the inherited $39.05 core subtotal and FY2028 minimum cash headroom of −$11,184.33 million. FY2026–30 accounting and signed FCFF routes reconcile. Funding breaches remain visible. The [evidence ledger](evidence-ledger.md) records source definitions, the September 10 cutoff, model conventions, provisional policy and failure priorities.

- **Known answer.** In Aswath Damodaran’s Exxon Mobil classroom case, FCFF is $58bn − $3bn − $1bn = $54bn. The independently calculated stable-growth EV is $54bn × 1.02 ÷ (0.08 − 0.02) = $918bn. Subtract $10bn of debt to obtain $908bn equity. The reused DCF reproduces the case by discounting one explicit year and the subsequent perpetuity. The test tolerance is $0.00000001bn. This checks DCF arithmetic against published inputs and a hand-derived answer. It does not validate Amazon terminal economics. [Published slide 5](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/valclose09.pdf#page=3)
- **Cross-component contradiction.** An explicitly fictional $350–$400 per-share value range clears the margin-of-safety rule at the $251.89 reference. Passing negative corporate cash headroom to the real portfolio function blocks direct allocation, even when the supplied funding status flag says pass. The positive control uses zero headroom and isolated hypothetical verified evidence. These are development cases and do not appraise Amazon.
- **Contract and application.** Automated checks reject mismatched issuer, dates, currency and scale, test portfolio caps and scenario economics, reproduce the frozen output and exercise the Streamlit reset. The first run failed because the UI test selected the first enumerated button. Using the reset button's explicit key resolved the selector issue. [Passing suite](development-tests.txt) · [First run](development-first-failure.txt)
- **Technical launch.** Windows Python 3.13.7 with installed Streamlit 1.66.0, Altair 6.3.0 and pandas 3.0.6. Streamlit served the landing page and health endpoint with HTTP 200. An initial inline launch probe failed on PowerShell argument quoting and succeeded from a temporary Python file. AppTest separately exercised rendering and reset. No fresh dependency installation or human cold run is claimed.
- **AI guard testing.** Authored development payloads test citation integrity, cutoff, duplicate economic events, coverage, packet retention and system-use behavior. The HTTP adapter test substitutes a mock Purdue response. These outputs are test fixtures and do not constitute an actual AI response or challenge.
- **Excerpt verification.** All five curated excerpts matched the archived 10-Q text after line breaks, amount spacing and a page header were normalized. This check verifies transcription and supports the quotation guard. Personal cash-flow interpretation is pending.

## Phase 2 development verification

- **26 tests passed** from a fresh source-only copy using Windows x64 CPython 3.13.7 and a separate initially empty package target installed from `requirements-lock.txt`. The run excluded the preexisting package path and Purdue credentials. The sandboxed package-index attempt could not resolve the packages; installation and clean testing succeeded under the authorized Windows account using cached wheels where available. This was an automated setup/launch test, and the independent human cold run is pending. [Phase 2 test log](phase2-tests.txt)
- Bounds and financing probes cover stacked extremes, no modeled revolver, no assumed FY2027 issue, and alternative operating floor levels. Wrong types, missing and malformed ledgers, future dates, duplicate evidence keys, unsupported tags, invalid terminal timing, and existing mandate breaches are checked.
- A hypothetical 503 exercises the API error path. The same guard accepts a labeled manual fixture. An unsupported payload cannot acquire a cited disposition. Mixed flags require separate source-linked dispositions; a qualifying unresolved item defers committee review while deterministic allocation is unchanged. The suite claims no external API success or student approval.
- Headless Chrome rendered the actual offline views at 1440 × 1280 through Streamlit. All four views were visually inspected. The saved local screenshots are review aids and stay outside the submission Git tree.

## Phase 3 development verification

Decision attribution groups the actual base blockers into issuer funding, valuation and portfolio evidence. A new regression test clears funding in an isolated fixture and verifies that the other two blockers and the 0% allocation remain. The earlier contradiction and positive-control tests isolate the effect of funding with the other gates satisfied. These checks are distinct from the designated locked experiment. See the [Phase 3 suite](phase3-tests.txt) and [three-perspective review](phase3-adversarial-review.md).

## Phase 5 approval and ordinary financing sensitivity

The student provided written [approval of all seven classroom financial policies](student-financial-assumptions.md), including stress testing each financing source and both together. The combined ordinary development sensitivity produced FY2028 headroom of **−$50.44bn**, with accounting checks passing and the funding threshold breached. All 30 ordinary tests passed against the updated visible output. The baseline, numerical policy thresholds and draft decisions remain unchanged. This sensitivity is separate from the designated Locked Changed-Input experiment. It does not document personal source reconciliation, an actual AI review or approval of either final recommendation.

## Phase 5 student source adjudication

The [student's approved record](student-source-reconciliation.md) preserves the preliminary filing review, the follow-up questions about the $39,767m historical outflow and bridge, and the student's approval of the $61,067m limited modeled amount and the $21,300m core cash deduction. An unused strategic asset helper was removed because the filing leaves conditional overlap risk. This is not a finding of an accounting error. The bridge rejects a nonzero add-on, and the original remains in Git history. The active base output remains unchanged.

## Material AI-use record

On December 5, 2026, OpenAI Codex assisted with the project audit, architecture, financial integration, implementation, adversarial QA, visual inspection, decision attribution, evidence selection, development tests and preparation of student guides and rehearsal outlines. The specific model version was not exposed in this work session. Deterministic comparisons in the suite and the published training check constrain those contributions. Andrew Pienkos approved the [personal source reconciliation](student-source-reconciliation.md). The actual AI review and student challenge remain pending.

The configured in-app route is Purdue GenAI Studio, with the actual model ID supplied by the API user. A review groups passages, explains cash-versus-commitment distinctions and surfaces possible double counts. Guards validate structure, source coverage, dated availability, exact quoted spans and duplicate economic events. Interpretation still requires a human check against the source and cash schedule. A guarded flag can defer committee review. No AI response changes the filing input ledger or selects trades.

**Actual filing review and human challenge.** On 2026-12-06 at 02:25:21 UTC, Purdue GenAI Studio returned a response from `gemma4:26b-a4b`. The original guard rejected the opening Markdown fence with a JSON parse error at line 1, column 1. A local replay that unwraps only a complete single fence reached the substantive guard, which rejected the response for combining the separate Note 5 debt issuance with the OpenAI investment event. The original response and replay are preserved separately. No financial content was altered. The revised prompt distinguishes reporting timing from transaction identity, and all 33 ordinary tests passed. An admitted retry and personal disposition remain pending. Retain the tool/model, UTC timestamp, exact system/user messages, raw response, guard disposition, source check, personal correction or supported acceptance, and effect on committee use. Use the documented manual route if the API fails. Store only reviewed, non-sensitive evidence in the grading bundle. [Purdue API documentation](https://docs.rcac.purdue.edu/services/genai/api/)

## Open evidence

| Item | Status |
|---|---|
| Locked Changed-Input Record | Awaiting the student's AI-off prediction and published GitHub commit. The designated change and run have not occurred. [Protocol](locked-changed-input-workflow.md) |
| README-only independent human cold run | Pending. Record machine, exact commands, elapsed time, first failure, resolution and visible result. Existing development testing does not fulfill this item. |
| Assumption approval and source sign-off | Seven classroom policies and the designated OpenAI source reconciliation approved. Final recommendation sign-off remains pending. |
| Submission verification | Awaiting final rubric instructions, frozen manifest permalinks, recordings, corrected transcripts, access checks and Brightspace receipt. |
