# CapitalGuard handoff

## Repository and current decision

- Public repository: https://github.com/acpienkos/FIN439-CapitalGuard. The current verified commit is the latest `main` on GitHub; run `git rev-parse HEAD` and `git ls-remote origin refs/heads/main` to confirm the exact synchronized hash.
- Local repository: `%USERPROFILE%\Documents\Codex\CapitalGuard`. Previous Project 1 and Project 2 submissions were not modified.
- Approved recommendations: **0% new direct AMZN exposure** and **Revise before committee use**. The student personally approved both. The three YouTube videos and student-supplied script-derived plain-text transcripts are present. The student reports that a roommate independently launched the app successfully; details are recorded in [the human launch record](evidence/human-cold-run.md). This is not comprehensive independent verification of financial results. Logged-out visual/playback check, caption correction, exact video timestamp indices, final manifest verification and Brightspace receipt remain outstanding.
- Do not make another Purdue API request or rerun the designated Locked Changed-Input experiment. Its prediction and full record are published and preserved.

## Launch and ordinary checks

From repository root in PowerShell:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-lock.txt
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1
.\tools\capstone.ps1 test
```

Open http://127.0.0.1:8501. The offline case requires no key. The recorded final development suite is [phase-final-tests.txt](phase-final-tests.txt). `./tools/capstone.ps1 status` and `links` are expected to report open video/transcript/submission rows until genuine evidence is added.

## Financial facts and architecture

- Historical cutoff: September 10, 2026. Base modeled funding headroom is **−$11.18bn in FY2028**; FY2029 is **−$3.97bn** against the hypothetical $25bn floor. The +5pp AWS test passes the funding gate at **$0.00bn** headroom but retains a modeled FY2028 revolver draw; overall investment eligibility remains Fail.
- Diagnostic core DCF: **$39.05/share** versus a dated **$251.89** reference; terminal PV is **111.2%** of operating EV. No defensible full equity range is established. The portfolio is synthetic with 3.40% indirect AMZN exposure and a 3.33% illustrative direct stress ceiling; actual holdings are not verified.
- The student reconciled $39.767bn of relevant investing outflow through June 30 plus one $21.300bn subsequent OpenAI payment = $61.067bn known modeled inputs, not complete full-year activity. Cash is deducted once; uncertain strategic asset add-on remains quarantined.
- `coursework/model.py` and `statements.py` produce signed forecasts and financing. `finance.py` passes typed issuer evidence to portfolio eligibility. `evidence_review.py` implements guarded Purdue narrative review; actual responses/replays and student dispositions live in `docs/evidence/`.

## Completed work

The actual AI review and human dispositions, source reconciliation, seven policy approvals, final recommendation approvals, publicly committed prediction, authorized locked experiment and student reflection are documented in the validation record and [locked record](locked-changed-input-record.md). The latest ordinary suite passed 34 tests. No test log is a human cold run.

## Exact next steps

1. If available, add the roommate's actual setup details and feedback to [the human launch record](evidence/human-cold-run.md). Do not characterize the reported launch as comprehensive financial validation.
2. In a signed-out browser, play all three links in the README; check face/disclosures, English captions, and that Video 3 opens on the live app. Review each supplied transcript against the actual captions/audio, correct material terms, and add exact timestamp indices.
3. Complete `docs/submission-manifest.csv` with observed access/caption results, timestamp indices and final frozen file links. Run `./tools/capstone.ps1 status` and `links`, then push the genuine final evidence. The automated tools are not substitutes for playback.
4. In Brightspace’s official FIN 43900 Capstone final assignment, attach the frozen `docs/decision-memo.md`, `docs/validation-and-ai-use.md`, `docs/launch-post.md`, `docs/submission-manifest.csv`, and the three transcript files. Enter the public repository and YouTube links where requested. Verify each item and save the real receipt; check Brightspace for exact fields/deadline.

The chronological [final student checklist](final-student-submission-checklist.md) is the authoritative local workflow. The decision memo, requirement matrix and Project 1 remediation matrix explain the financial conditions and completed criteria. Keep hypothetical policy separate from historical facts, and never present the synthetic portfolio as verified holdings.
