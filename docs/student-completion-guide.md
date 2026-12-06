# CapitalGuard student completion guide

This guide is for the student-owned evidence and final delivery. Complete the pre-run prediction and publication before executing the designated change. Keep each genuine output, including failed or unexpected results. The published course instructions describe the bundle. Use Brightspace to confirm the authoritative rubric, deadline, filename rules and grader identity. [Capstone brief](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/projects/capstone-integrated-financial-analysis-system.md)

## 1. Publish the working baseline

1. Sign in to GitHub and create an [empty repository](https://github.com/new) named `CapitalGuard`. Skip initialization with a README, license or .gitignore. Select visibility deliberately. If private, grant access to the grader identity listed in Brightspace. Use the [publication preflight](publication-preflight.md) to confirm the files are ready to share.
2. Run the following in PowerShell. Replace the URL with the real repository URL. If Git is absent from PATH, replace `git` with `& 'C:/Program Files/Git/cmd/git.exe'`.

```powershell
Set-Location (Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Codex\CapitalGuard')
git status --short
git remote -v
git log -1 --oneline
git remote add origin 'https://github.com/YOUR-ACCOUNT/CapitalGuard.git'
git push -u origin main
git rev-parse HEAD
git ls-remote origin refs/heads/main
```

3. An existing `origin` may already be configured. Inspect its URL before replacing or pushing it. Confirm the full hash from `git rev-parse HEAD` matches GitHub. Save its permalink as the code baseline. If you subsequently change the approved policy or model, finalize and publish that new baseline before writing the locked prediction.
4. Schedule the cold run now. The reviewer should get only the README permalink and ordinary repository access. Steps 2 and 3 below can proceed while reviewer timing is arranged.

## 2. Check the recorded policy approval and reconcile one material filing input yourself

The [seven classroom policy decisions](student-financial-assumptions.md) are recorded from your written approval. Use the steps below for the independent filing reconciliation and for any later policy revision.

- Read the evidence ledger, memo and Portfolio eligibility view. Write your own reasoning for the decision cutoff, corporate cash floor, cash-funded sleeve, horizon, reserve, direct and look-through caps, stress loss budget, and margin-of-safety rule. Keep source findings, hypothetical policy and synthetic fixture assumptions distinct. Choose whether you approve these parameters for a **classroom decision aid**. If you change a policy value, update app and documentation consistently, run the tests, and freeze a fresh baseline.
- Before any filing reviewer call, open the original [Amazon Q2 10-Q](https://www.sec.gov/Archives/edgar/data/1018724/000101872426000026/amzn-20260630.htm). Use the cash-flow statement and related notes to compare a material cash use or financing item with `coursework/data/financial-review-inputs.csv`, `coursework/config.py` and the funding schedule in `coursework/model.py`. Check the reporting period, cash vs. commitment, sign and USD millions conversion. Confirm whether it belongs in the forecast, the point-in-time equity bridge, both under consistent treatment, or neither. Use the [Purdue review protocol](purdue-review.md) for source locations.
- Save your actual reconciliation and policy rationale in `docs/student-financial-review.md` or in a clearly attributed section of the validation record. Include filing URL, page or note, date, reported number and units, your calculation, relevant model line, and any correction or remaining uncertainty. This is your reconciliation. Leave any missing evidence open.

## 3. Run and document the actual AI evidence review

Use PowerShell 7 in the repository root. Install the locked dependencies if needed and start the app. Set the key and the model ID shown in your own GenAI Studio account before starting the process. Keep the key out of every evidence file, screenshot and commit.

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-lock.txt
$env:GENAI_API_KEY = Read-Host 'Purdue GenAI Studio API key' -MaskInput
$env:GENAI_MODEL = Read-Host 'Authorized Purdue model ID'
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1
```

1. Open `http://127.0.0.1:8501`, select **Evidence & validation**, review the dated excerpts and exact prompt, and use **Request Purdue GenAI Studio review**. The [Purdue RCAC guide](https://docs.rcac.purdue.edu/services/genai/api/) describes creating the API key and viewing available models.
2. If the API fails, preserve the actual error and use **Manual fallback**. Send the exact displayed system message and prompt to the approved tool, paste its unedited response, and identify the actual tool and model. Keep rejected output if relevant.
3. Compare each material assertion with your independent source check. Explain your actual challenge, the source that supported or contradicted the model, how the output survived or changed, and what happened to committee-use status under the real guard. Correct an error only if one occurred. If the review survives your challenge, record the check and what evidence would have overturned it.
4. Use the cited source menu and personal disposition form to record your conclusion for each relevant event. Download the review record and preserve the original too if it materially differs. Suggested destination for reviewed, publishable evidence is `docs/evidence/ai-review.json`. Link it from `docs/validation-and-ai-use.md` and record the date, provider/model, exact prompt, raw output and guard result. Check the packet before Git. Use the ignored `private-evidence/` folder for nonpublic working material only.
5. Stop the app with Ctrl+C. Clear the session variables if using the same terminal for the independent experiment.

```powershell
Remove-Item Env:GENAI_API_KEY,Env:GENAI_MODEL -ErrorAction SilentlyContinue
```

## 4. Lock and perform the student-run experiment

1. Close AI tools and disable AI assistance in the editor. Confirm the posted code baseline. Do not run the designated changed case or ask AI for a direction or magnitude. Independently choose and write your prediction in a new `docs/locked-prediction.md` using the [locked record fields](locked-changed-input-workflow.md).
2. Commit **your unchanged prediction** and push it before executing the designated test. Make sure you have configured your personal Git author identity for this commit. Capture the GitHub permalink and publication verification time.

```powershell
git status --short
git add -- docs/locked-prediction.md
git diff --cached --name-only
git commit -m 'Lock my independent changed-input prediction'
git push origin main
git rev-parse HEAD
git ls-remote origin refs/heads/main
Get-Date -Format o
```

3. Open the actual GitHub commit. Verify the changed path and hash. If the push fails or the commit cannot be verified, stop before running the experiment. Save the URL and wall-clock verification time.
4. Keep AI closed for the designated run and initial reconciliation. Open the frozen version, **Reset to base case**, and save **Download deterministic case output** under `docs/evidence/locked-before.json`. Make exactly the change in your published prediction. Save the changed output separately as `docs/evidence/locked-after.json` and record time, commit, scenario and control settings. Reset and compare the restored result if practicable.
5. Write what actually happened and compare it with the original prediction. Include units, direction, affected gate or constraints, why the result moved or held, and the effect on the committee action. Add this post-run evidence separately to the validation record and leave the prediction intact. Document any deviation rather than rerunning silently.

## 5. Collect the uncoached human cold run

Ask your reviewer to use a fresh folder or another machine, follow only the frozen README and reach the documented base decision. Do not send them private datasets, an internal setup script, a key, or directions you expect them to infer. Ask for environment, exact commands, elapsed time, first failure, any uncoached adjustment, and the decision/output they reached. Record the actual observations in `docs/evidence/human-cold-run.md` or in the validation record. If you repair a failure, preserve the original and identify the version tested on retry. Obtain permission before identifying the reviewer publicly.

## 6. Record the three videos and correct their transcripts

Freeze a working app and consistent figures before recording. Start with the AI-use, student-ownership and educational/non-advice disclosures. Show your face on camera. Follow the [three speaking outlines](video-outlines.md). Video 3 must open with the running application. Describe genuine outstanding evidence as pending if it has not occurred.

| Video | Target | Maximum | Transcript path |
|---|---:|---:|---|
| 1 · Building with AI | 5:20 | 6:00 | `docs/transcript-video-1.txt` |
| 2 · Technical overview | 8:45 | 10:00 | `docs/transcript-video-2.txt` |
| 3 · Committee presentation | 6:40 | 8:00 | `docs/transcript-video-3.txt` |

Upload each actual recording to YouTube with Unlisted or Public visibility and captions enabled. Use the actual recording or its generated captions to produce a faithful, timestamped transcript in the paths above. Fix misheard names, tickers, dollar amounts, percentages and technical terms. Verify the video and caption timing in a signed-out browser. Never convert an outline into a purported transcript.

## 7. Freeze the manifest and upload in Brightspace

1. Review the rendered memo, validation record and launch post. Align recommendation wording, numbers, cutoff and limitations with the displayed app and transcripts. Commit the actual evidence files and push. Use that full content commit for stable GitHub links.
2. Fill all 14 rows in `docs/submission-manifest.csv`. Use stable GitHub permalinks for applicable written and executed items and three direct YouTube URLs for videos. Add actual durations, timestamp indices, access checks and the frozen content commit. Keep optional deployment and the private Edition A/B comparison marked appropriately under the authoritative instructions. If the manifest is committed later, reference the frozen content commit rather than trying to put the manifest's own hash inside itself.
3. Verify the instructor can open a private repo and verify the videos without owner credentials. In Brightspace, attach the same final `docs/decision-memo.md`, `docs/validation-and-ai-use.md` and `docs/launch-post.md`, provide the manifest and requested video/repository links, and include corrected transcript attachments or stable links per the assignment. Check the required fields and save the actual receipt. Consult Brightspace for any differing instructions or filename requirements.
