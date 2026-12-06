# CapitalGuard handoff

## Baseline and launch

- Local repository: `Documents/Codex/CapitalGuard` under the Windows user's Documents folder. Historical development checkpoint `dc26883`. Run `git log -1 --oneline` to identify the exact later completion-kit baseline, and `git remote -v` to verify publication. The intended repository is `acpienkos/FIN439-CapitalGuard`. Only treat it as published after verifying GitHub and the exact commit. The local record, when available, is `completion-workspace/publication-verification.md`.
- Use standard Windows x64 Python 3.13 from the repository root.

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-lock.txt
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1
```

Open http://127.0.0.1:8501. The deterministic baseline runs offline after dependency installation. Use the [operational checklist](operational-checklist.md) for helper commands.

## Finance and architecture

- September 10, 2026 retrospective cutoff. Minimum base issuer headroom **−$11.18bn in FY2028** against a provisional **$25bn** floor. **$39.05** core DCF against **$251.89** dated reference and **111.2%** terminal PV / operating EV. The DCF is diagnostic and no investable whole-company range is established.
- Synthetic training portfolio. **3.40%** embedded AMZN, **3.33%** arithmetic direct sizing ceiling under the stress budget, **0%** new direct exposure recommended. The draft governance action is **revise**. Funding, valuation and portfolio evidence are separate purchase vetoes.
- `coursework/model.py` and `statements.py` build signed forecasts and financing. `finance.corporate` passes dated issuer evidence to `finance.allocate`; `decision_attribution` reports vetoes. `evidence_review.request_review`, `validate`, `personal_disposition` and `aggregate_disposition` implement the guarded review route. `app.py` presents four views and exports evidence.

## Evidence and next actions

- [Phase 4 preflight](phase4-preflight.md): 30 automated passes on the completion-kit source and verification of the locked Windows dependencies. [Phase 3 verification](phase3-tests.txt) documents the preceding financial baseline. The public Exxon known-answer check and explicit fictional funding contradiction were executed. The actual human cold run remains separate.
- [Visible output](visible-output.json), [memo](decision-memo.md), [validation](validation-and-ai-use.md), [launch draft](launch-post.md), [manifest](submission-manifest.csv), [requirement matrix](requirement-compliance.md).
- Follow the [student guide](student-completion-guide.md) and [operational checklist](operational-checklist.md). Book the reviewer now. Obtain personal source reconciliation and approval, genuine Purdue review and student challenge, prepublished AI-off prediction and subsequent actual runs, independent human cold run, then recordings and corrected transcripts. Finish the manifest and verify the Brightspace receipt.
- Never author, suggest or prematurely execute the locked prediction or designated experiment. Do not fabricate student decisions, AI output, human evidence or transcripts. Do not commit credentials or the local completion workspace. Use the public course brief and obtain the authoritative Brightspace instructions for any conflicting detail.
