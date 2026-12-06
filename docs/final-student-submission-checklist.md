# Final student completion checklist

This separates published material from genuine evidence only Andrew can create. The final committee decisions and classroom assumptions are approved; do not repeat those decisions unless you want to revise them.

## Published project

- Repository: https://github.com/acpienkos/FIN439-CapitalGuard
- README: https://github.com/acpienkos/FIN439-CapitalGuard/blob/main/README.md
- Approved memo: `docs/decision-memo.md`
- Validation/AI record: `docs/validation-and-ai-use.md`
- Launch post: `docs/launch-post.md`
- Locked record: `docs/locked-changed-input-record.md` (do not rerun or edit the original prediction)
- Video scripts and screen cues: `docs/video-speaking-scripts.md`; outlines: `docs/video-outlines.md`
- Manifest to finish after recording: `docs/submission-manifest.csv`

## Do these in order

1. **Independent cold run.** Send `docs/cold-run-request.md` to a friend. Provide only the public README link. Ask them to use a clean folder/computer and record real commands, environment, duration, first failure, any uncoached workaround and result. Copy `docs/evidence-templates/human-cold-run.md` to `docs/evidence/human-cold-run.md` only after the reviewer completes it; do not script or fill this in for them. If a failure needs repair, record the failed attempt and tested fix separately.
2. **Reconcile final evidence and freeze.** Check memo, README, app, validation record, `docs/visible-output.json`, AI source packets and locked records for consistent amounts and dates. Do not change historical records to fit the presentation. Run `./tools/capstone.ps1 test`; then `./tools/capstone.ps1 links`. Preserve logs if useful. Commit and push any legitimate final evidence.
3. **Record three videos.** Use `docs/video-speaking-scripts.md`, show your face and open each with the AI-use/ownership and educational/non-advice disclosures. Targets: 5:20 (max 6:00), 8:45 (max 10:00), 6:40 (max 8:00). Video 3 must open with CapitalGuard already running. Be accurate if the cold run is still pending. Explain the calculations in your own words.
4. **Caption and correct actual transcripts.** Upload each actual video to YouTube as Public or Unlisted, never Private. Enable captions. Download the transcript for each recording and correct names, dates, tickers, amounts, units, percentages and finance terms. Save as `docs/transcript-video-1.txt`, `docs/transcript-video-2.txt`, and `docs/transcript-video-3.txt`. Never submit these scripts as transcripts.
5. **Finish the 14-row manifest.** In `docs/submission-manifest.csv`, enter real GitHub permalinks, three direct video URLs, actual titles/durations, timestamp indices for rubric evidence, access checked while signed out, and frozen commit. Keep rows pending until the evidence exists. `./tools/capstone.ps1 status` and `links` are mechanical checks, not proof that you watched videos or that captions are accurate.
6. **Submit to Brightspace.** Open the official FIN 43900 AI in Finance Capstone final assignment. Attach the exact frozen repository copies of `docs/decision-memo.md` and `docs/validation-and-ai-use.md`, plus `docs/launch-post.md`, the completed manifest and three corrected transcript `.txt` files (or exact link method the assignment specifies). Enter the public repo and three video links. Verify every attachment/link and save the actual Brightspace submission receipt. Do not mark submission complete without the receipt.
7. **Final access check.** Open repository and videos in a signed-out browser; confirm videos are playable with captions. Preserve actual URLs, access result, timestamp indices, durations and receipt in the manifest/workspace.

## Student-owned evidence still outstanding

- Independent reviewer observations in `docs/evidence/human-cold-run.md`.
- Three actual video URLs and measured durations.
- Three corrected transcripts from actual recordings.
- Timestamp indices for required evidence in each video.
- Signed-out link and caption checks.
- Completed final manifest and actual Brightspace attachments/receipt.

No reviewer, recording, transcript or receipt is represented as complete yet. The published capstone report and AI review are genuine; no further Purdue request is needed.
