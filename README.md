# CapitalGuard

OpenAI Codex assisted with design, implementation and validation. Purdue GenAI Studio is the configured filing review service. Andrew Pienkos owns the final analysis and decision after personal review.

For education only. This is not investment advice.

CapitalGuard links an Amazon financial forecast to a hypothetical long-term portfolio's direct-equity eligibility. The decision view identifies which evidence gaps independently prevent a purchase. The student personally approved **0% new direct AMZN exposure** and **Revise before committee use**. These are separate decisions: current investment eligibility is Fail, and the system remains an educational prototype pending an independent README-only run and stronger live-use evidence. At the September 10, 2026 retrospective cutoff, modeled base cash headroom reaches −$11.18 billion in FY2028. The core DCF, $39.05 per share against a dated $251.89 reference, is diagnostic. The portfolio holdings and stress are synthetic.

**Development status.** The offline app, integrated decision, known-answer case and automated checks are complete. The student approved the classroom financial assumptions, personally reconciled the subsequent OpenAI payment, assessed the actual Purdue review, and approved both final recommendations. The [Locked Changed-Input Record](docs/locked-changed-input-record.md) preserves the public pre-run prediction, authorized calculation, restoration and reflection. Three capstone videos have now been uploaded and their supplied script-derived transcripts are in the repository. Playback/caption verification, exact timestamp indices, the independent human cold run, and Brightspace submission/receipt remain outstanding. See the evidence notes below; no student-owned review is claimed before it occurs. [Assumption approval](docs/student-financial-assumptions.md)

## Capstone videos and transcript evidence

- [Video 1 — Building with AI](https://youtu.be/pHQtCYyt7n0) — 5:59; [plain-text transcript](docs/transcript-video-1.txt).
- [Video 2 – Technical Walkthrough](https://youtu.be/OPAy9S3k8Uw) — 9:50; [plain-text transcript](docs/transcript-video-2.txt).
- [Video 3 – Investment Committee Presentation](https://youtu.be/OfsWtj6UYyU) — 6:38; [plain-text transcript](docs/transcript-video-3.txt).

The titles were confirmed from YouTube metadata; runtimes are presenter supplied and match the supplied transcript PDFs. The transcript files preserve the presenter’s supplied script-derived wording and disclose that audio/captions were not independently checked. Public player metadata advertises English auto-generated caption tracks, with player metadata reporting their initial state as OFF_RECOMMENDED, but signed-out playback, visible webcam/app content, caption accuracy, and segment timestamps still require a manual review.

## Launch on Windows

Use standard 64-bit Python 3.13 and PowerShell. Open PowerShell at the repository root, then run:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-lock.txt
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1
```

Open [http://127.0.0.1:8501](http://127.0.0.1:8501). If Python is installed without the Windows launcher, replace the first line with `python -m venv .venv` using Python 3.13. Package installation needs internet. The base application and tests run offline after installation, with no private files or API key.

1. Read the two decisions on **Committee decision**.
2. Inspect cash versus the floor on **Corporate finance**. Named scenarios stand on their own. Sidebar overlays apply to the selected scenario. Use **Reset to base case** to clear them.
3. Open **Portfolio eligibility** to follow cash headroom through the funding gate to the decision ceiling. The sizing table distinguishes arithmetic constraints from eligibility.
4. Open **Evidence & validation** to inspect the source passages, known-answer case, or download the deterministic output. Offline mode shows filing review pending.

For the baseline JSON and development suite:

```powershell
.\.venv\Scripts\python.exe -m finance
.\.venv\Scripts\python.exe -m unittest -v
```

The expected base result is in [visible-output.json](docs/visible-output.json). The clean-environment data path uses the bundled case exclusively. The [validation record](docs/validation-and-ai-use.md) distinguishes automated setup and launch from the independent human README-only run, which is pending. The lock targets Windows x64 and Python 3.13.

The [operational checklist](docs/operational-checklist.md) has optional PowerShell commands for setup, launch and read-only readiness checks.

## Filing review

To enable the optional authenticated request in the same PowerShell session as Streamlit:

```powershell
$env:GENAI_API_KEY = Read-Host 'Purdue GenAI Studio API key' -MaskInput
$env:GENAI_MODEL = Read-Host 'Purdue model ID'
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1
```

Use PowerShell 7 for `-MaskInput`. Variables are read from the launch environment. The example configuration lists names only. Get your key and an authorized model ID from the [Purdue RCAC guide](https://docs.rcac.purdue.edu/services/genai/api/). Click **Request Purdue GenAI Studio review** only when ready to send the displayed filing excerpts to Purdue. Download the review record before closing the session.

Personally reconcile the source before clicking the API button. Follow the [student review protocol](docs/purdue-review.md) to capture and challenge the actual response. On API failure, expand **Manual fallback**. Send the exact displayed system message and prompt to the approved model. Paste the raw response and actual tool/model name. Run the same guards, compare the result against the filing and cash schedule, enter your personal disposition, and download the record. An invalid packet remains invalid and downloadable. An admissible flagged item can defer committee use pending review. Neither route turns model language into accounting inputs.

## Data and repository map

- `coursework/` contains the adapted corporate engine and reused portfolio helper. [Reuse and data ledger](docs/evidence-ledger.md)
- `finance.py` constructs the typed issuer contract and evaluates allocation and review limits.
- `data/` contains a deterministic synthetic portfolio fixture and short dated filing excerpts.
- `evidence_review.py` submits and validates filing-narrative interpretations.
- `app.py` is the Streamlit interface and `test_capitalguard.py` verifies development behavior.
- [Approved decision memo](docs/decision-memo.md) · [Validation and AI use](docs/validation-and-ai-use.md) · [Launch draft](docs/launch-post.md) · [Manifest](docs/submission-manifest.csv)
- [Evidence templates](docs/evidence-templates/START-HERE.md) · [Grading risks](docs/final-grading-risks.md) · [Portable handoff](docs/handoff.md)
- [Final student submission checklist](docs/final-student-submission-checklist.md) · [Cold-run request](docs/cold-run-request.md) · [Video speaking scripts](docs/video-speaking-scripts.md) · [Video outlines](docs/video-outlines.md) · [Committee defense](docs/committee-defense.md)
- [Three-perspective review](docs/phase3-adversarial-review.md) · [Requirement compliance](docs/requirement-compliance.md) · [Project 1 feedback remediation](docs/project1-remediation.md) · [Adversarial review](docs/adversarial-review.md) · [Publication preflight](docs/publication-preflight.md)
- The [completed locked record](docs/locked-changed-input-record.md) preserves the public pre-run prediction and the authorized run. Do not rerun it.
