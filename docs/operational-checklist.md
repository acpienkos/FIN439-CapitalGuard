# CapitalGuard tomorrow checklist

Use the [student completion guide](student-completion-guide.md) for detailed procedures and the [blank evidence templates](evidence-templates/START-HERE.md) as private working copies. The ignored `completion-workspace/` is for genuine draft evidence. Publish only reviewed, grading-relevant records.

1. **Open the public baseline and book the reviewer.** Check GitHub `main` and the README. Confirm the Brightspace submission instructions and give a reviewer the README permalink only. The review runs independently while you work.
2. **Approve the policy and reconcile a source.** Fill your own finance and cash-input records. Keep corporate policy, historical facts, synthetic input and modeled output separate.
3. **Run the real AI review.** Set the Purdue variables in the launch shell. Run the presence check, launch the app, open **Evidence & validation**, review the source, and capture the actual AI and your disposition. If the API fails, use the exact-prompt manual protocol and retain the actual output. [Purdue review](purdue-review.md)
4. **Complete the locked sequence separately.** With AI closed, write your independent prediction. Commit and push it before the designated experiment. Verify the public full-hash link and capture the verification time. Then and only then run, retain the original outputs and reconcile. [Locked workflow](locked-changed-input-workflow.md)
5. **Freeze the decision and record.** Confirm both recommendations and the consistent evidence numbers, then record the three videos. Video 3 opens on the running app. Correct actual captions/transcripts, record true durations and timestamps, and play the links signed out. [Video outlines](video-outlines.md)
6. **Package the genuine evidence.** Update `docs/submission-manifest.csv` from the working copy, include the AI file/function and use commit permalinks. The mechanical checker accepts final rows with status `final`, access `yes`, actual video durations in M:SS and full 40-character content commits. Use standard YouTube watch or short URLs without tracking parameters. A status or links check can report open items and exit 1 while work is outstanding.
7. **Submit in Brightspace.** Verify date and assignment instructions. Attach the same frozen Markdown, manifest and required accessible video/transcript links. Confirm and save the receipt.

## Commands from the repository root

```powershell
.\tools\capstone.ps1 setup
.\tools\capstone.ps1 dependencies
.\tools\capstone.ps1 test
.\tools\capstone.ps1 purdue
.\tools\capstone.ps1 launch
.\tools\capstone.ps1 status
.\tools\capstone.ps1 links
```

Run `setup` only if needed. Open http://127.0.0.1:8501 after `launch`. Purdue checks environment-variable presence without displaying values or making an AI request. Link checks are anonymous and read-only. HTTP 200 does not establish that a YouTube recording plays or has corrected captions, so confirm that manually. The helpers do not run the locked experiment, transmit files or publish commits. If your shell cannot run PowerShell scripts, use the direct launch commands in the [README](../README.md).
