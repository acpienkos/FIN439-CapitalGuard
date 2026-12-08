# CapitalGuard — Integrated Corporate Finance & Portfolio Risk Analysis

**AI and authorship disclosure.** OpenAI Codex assisted with design, implementation, testing, documentation, and validation workflows. Purdue GenAI Studio was used for a guarded filing-narrative review. Original responses, guard outcomes, and Andrew Pienkos's personal assessment are preserved. Andrew made the final financial judgments and recommendations after personal review.

For education only. This is not investment advice.

CapitalGuard links an Amazon corporate cash-flow forecast to a hypothetical long-term portfolio's direct-equity eligibility. The student's personally approved financial action is **0% new direct AMZN exposure**. The separate system-use recommendation is **Revise before committee use**.

At the September 10, 2026 retrospective cutoff, base-case cash headroom reaches **−$11.18 billion in FY2028** against a **$25 billion policy floor**. The diagnostic core DCF is **$39.05/share** versus a dated $251.89 reference. This is not a price target: the evidence does not establish a defensible fair-value range. The portfolio is a disclosed synthetic training fixture. Financing sources are assumptions, not guaranteed funding.

## Videos and transcripts

- [Video 1 — Building with AI](https://youtu.be/pHQtCYyt7n0), 5:59 · [transcript](docs/transcript-video-1.txt)
- [Video 2 — Technical Walkthrough](https://youtu.be/OPAy9S3k8Uw), 9:50 · [transcript](docs/transcript-video-2.txt)
- [Video 3 — Investment Committee Presentation](https://youtu.be/OfsWtj6UYyU), 6:38 · [transcript](docs/transcript-video-3.txt)

Transcript text came from supplied PDFs; the presenter says the scripts were read word for word. Audio and caption accuracy have not been independently checked. The initial independent launch attempt failed; after reported remediation, the student reports that a roommate independently launched the app successfully on their own computer. This confirms an application launch, not a README-only reproduction or comprehensive verification of financial results. See the [launch record and limits](docs/evidence/human-cold-run.md); automated tests and a successful launch do not independently verify every result.

## Before you start

These steps are for Windows 10/11, 64-bit **Python 3.13**, and Visual Studio Code (VS Code). Internet is needed to download the repository and packages. Once installed, the offline app needs no private files or API key.

Download or clone the **entire repository**, not just this README. The correct project folder contains `app.py`, `requirements.txt`, `requirements-lock.txt`, and the `coursework`, `data`, and `docs` folders.

Prerequisites:
1. Install Python 3.13 for Windows from [python.org](https://www.python.org/downloads/windows/). Include the Python launcher (`py`) if offered.
2. Install [Visual Studio Code](https://code.visualstudio.com/).
3. For Git cloning only, install [Git for Windows](https://git-scm.com/download/win). ZIP download does not need Git.

## Get the whole repository — choose one method

### A. Download and extract ZIP (no Git required)
1. Open the [public repository](https://github.com/acpienkos/FIN439-CapitalGuard). Click the green **Code** button, then **Download ZIP**.
2. In Downloads, right-click `FIN439-CapitalGuard-main.zip` → **Extract All…** → **Extract**.
3. In VS Code choose **File → Open Folder…** and select the extracted **`FIN439-CapitalGuard-main`** folder itself. It must directly contain `app.py` and `requirements.txt`. Do not open the ZIP or just the README.
4. Choose **Terminal → New Terminal** in VS Code; verify the folder below.

### B. Clone in VS Code with Git
1. Install Git for Windows, then restart VS Code.
2. Press **Ctrl+Shift+P**, type **Git: Clone**, select it.
3. Paste: `https://github.com/acpienkos/FIN439-CapitalGuard.git`
4. In the folder picker choose a parent/destination such as Documents. VS Code creates a new `FIN439-CapitalGuard` folder there. Do not choose an unrelated project folder.
5. When asked, choose **Open**. If not asked, use **File → Open Folder…** and select the new `FIN439-CapitalGuard` folder.
6. Choose **Terminal → New Terminal**. Verify the folder below before installing. Public GitHub cloning does not require sign-in. If Git: Clone is missing, install Git and restart VS Code.

## Verify the project folder before installation

In VS Code select **Terminal → New Terminal**.

PowerShell:
```powershell
Get-Location
Test-Path .\app.py
Test-Path .\requirements.txt
```

Command Prompt (`cmd.exe`):
```bat
cd
dir app.py requirements.txt
```

The printed folder should end in `FIN439-CapitalGuard-main` (ZIP) or `FIN439-CapitalGuard` (Git). Both file checks must succeed / both files must be listed. If not, use **File → Open Folder** and choose the correct project root. Do not install until `requirements.txt` is present.

Check Python:
```text
py -3.13 --version
```
Expected: Python 3.13.x. If `py` is not recognized, install Python 3.13 with the launcher and reopen VS Code. If only `python` is available, use it below only after `python --version` confirms 3.13.x.

If both `python` and `py` are not recognized, first check for an existing installation before installing another copy. In PowerShell, run `Get-Command python,py,uv -ErrorAction SilentlyContinue` and `uv python list --only-installed`. If `uv` lists an installed Python version compatible with the dependencies, use that managed interpreter directly to create `.venv`; it need not be added to PATH. For example, if the listing includes Python 3.14:

```powershell
uv venv --python 3.14 .venv
uv pip install --python .venv\Scripts\python.exe -r requirements.txt
```

The commands above install the authoritative direct dependencies from `requirements.txt`. `requirements-lock.txt` records the tested Python 3.13 environment; do not use it as a substitute for `requirements.txt` when using another compatible Python version.

If no compatible Python is listed, install 64-bit Python 3.13 from [python.org](https://www.python.org/downloads/windows/) or Windows Package Manager with `winget install Python.Python.3.13`. In the installer, enable **Add python.exe to PATH** and include the Python launcher if offered. Close and reopen VS Code after installation, then check `py -3.13 --version` or `python --version` again. A terminal already open during installation keeps its old PATH.

If Python is installed but commands still fail, use Windows Settings to find **Manage app execution aliases** and turn off Store aliases for `python.exe`/`python3.exe` if they intercept the command. Then repair Python from **Installed apps → Python 3.13 → Modify** and enable PATH/launcher options, or add the actual Python install folder and its `Scripts` subfolder to the user `Path` in **Edit environment variables for your account**. Open a new terminal afterward. As a temporary workaround, create `.venv` using the full path to the installed `python.exe`; do not add `.venv` itself to permanent PATH.

## Install dependencies

From the verified project root, create a virtual environment and invoke its Python executable directly. This works in PowerShell and Command Prompt and does not require activation or PowerShell scripts. `requirements.txt` is the authoritative direct dependency file; `requirements-lock.txt` records the tested Windows/Python environment.

```text
py -3.13 -m venv .venv
.venv\Scripts\python.exe -m pip install --upgrade pip
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Wait for pip to finish. Package installation requires internet. If using `python` instead of `py`, replace only `py -3.13` in the first command with `python`.

## Launch and expected output

Keep the same terminal in the project root and run:
```text
.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1 --server.port 8501
```
Keep the terminal open. If a browser does not open automatically, visit **http://127.0.0.1:8501**. Stop with Ctrl+C in the terminal.

Baseline checkpoints:
- FY2028 worst cash headroom: about **−$11.18B**, funding eligibility **Fail**.
- Diagnostic core DCF: about **$39.05/share**, with no defensible fair-value range.
- Overall investment eligibility: **Fail**; recommended new direct AMZN allocation: **0%**.
- System use: **Revise before committee use**.

The application includes bounded corporate-finance drivers, low/base/high scenarios, annual funding diagnostics, diagnostic DCF and comparable evidence, issuer-to-portfolio eligibility, risk limits, and a guarded AI filing-evidence workflow. It does not use live market prices or treat synthetic fund holdings as verified facts. These are deterministic model results under stated assumptions, not predictions. The student's approved policies, source reconciliation, actual AI dispositions, and final decisions are documented in the linked evidence records. Full output: [docs/visible-output.json](docs/visible-output.json). Navigate using the sidebar: Committee decision, Corporate finance, Portfolio eligibility, Evidence & validation.

Optional ordinary checks:
```text
.venv\Scripts\python.exe -m unittest -v
.venv\Scripts\python.exe tools/check_submission.py
```

## Troubleshooting

- **PowerShell access denied:** Do not run a `.ps1` setup script. Use VS Code's Command Prompt terminal (Terminal → New Terminal; select Command Prompt in the terminal profile menu) and direct `.venv\Scripts\python.exe` commands above. No administrator rights or activation is required.
- **`requirements.txt` missing / “could not open requirements file”:** Wrong folder or only a README was downloaded. Open the extracted/cloned project root in VS Code. Repeat `Get-Location`/`Test-Path` or `cd`/`dir` checks above.
- **Wrong working directory:** Change to the actual folder. PowerShell example: `cd "$HOME\Downloads\FIN439-CapitalGuard-main"`. Command Prompt example: `cd /d "%USERPROFILE%\Downloads\FIN439-CapitalGuard-main"`. Substitute your actual extraction location, then verify both files.
- **`py` unrecognized:** Install Python 3.13 with the launcher; restart VS Code. Or use `python` only if `python --version` confirms 3.13.x.
- **`python` and `py` both missing:** Check `uv python list --only-installed` for an installed Python compatible with the dependencies and use the `uv venv`/`uv pip` commands above. Otherwise install Python 3.13, enable PATH and the launcher in setup, and reopen VS Code. If already installed, check Windows app execution aliases and repair the user PATH as described above.
- **Missing Streamlit/package:** Ensure installation finished successfully, then run `.venv\Scripts\python.exe -m pip install -r requirements.txt` from the repository root. Do not use another Python's `pip`.
- **Port 8501 occupied:** Stop the other server with Ctrl+C, or run `.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1 --server.port 8502` and open http://127.0.0.1:8502.
- **Git: Clone absent:** Install Git for Windows and restart VS Code, or use ZIP method A.

## Optional Purdue filing review

Normal offline use needs no key. For the optional review, first read [docs/purdue-review.md](docs/purdue-review.md) and obtain authorized credentials/model information. Never commit or display the key. The AI interprets cited filing narrative; guards validate output, but AI cannot supply financial inputs, override deterministic controls, or replace student review. Genuine records and dispositions are under `docs/evidence/`.

## Project files

- `app.py` is the Streamlit interface; `finance.py` links issuer results to portfolio eligibility.
- `coursework/` contains adapted coursework; `data/` contains filing excerpts and the disclosed synthetic portfolio.
- `evidence_review.py` implements guarded Purdue review; `test_capitalguard.py` contains regression tests.
- [Decision memo](docs/decision-memo.md) · [Validation and AI use](docs/validation-and-ai-use.md) · [Launch-post draft](docs/launch-post.md) · [Manifest](docs/submission-manifest.csv)
- [Student guide](docs/student-completion-guide.md) · [Evidence ledger](docs/evidence-ledger.md) · [Cold-run record](docs/evidence/human-cold-run.md)
- The [Locked Changed-Input Record](docs/locked-changed-input-record.md) preserves the completed authorized experiment; do not rerun it.
