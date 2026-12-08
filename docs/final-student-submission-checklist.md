# Final student completion checklist — updated December 8, 2026

This checklist distinguishes published work from evidence only the student or an independent reviewer can supply. Both committee decisions and the classroom policy assumptions are personally approved. Do not rerun or alter the locked experiment.

## Published project and recordings

- Repository: https://github.com/acpienkos/FIN439-CapitalGuard
- README: https://github.com/acpienkos/FIN439-CapitalGuard/blob/main/README.md
- Approved memo: `docs/decision-memo.md`
- Validation/AI record: `docs/validation-and-ai-use.md`
- Launch-post draft: `docs/launch-post.md`
- Manifest: `docs/submission-manifest.csv`
- Locked record (do not rerun or edit the prediction): `docs/locked-changed-input-record.md`
- [Video 1 — Building with AI](https://youtu.be/pHQtCYyt7n0), 5:59; `docs/transcript-video-1.txt`
- [Video 2 – Technical Walkthrough](https://youtu.be/OPAy9S3k8Uw), 9:50; `docs/transcript-video-2.txt`
- [Video 3 – Investment Committee Presentation](https://youtu.be/OfsWtj6UYyU), 6:38; `docs/transcript-video-3.txt`

The supplied transcript PDFs say the presenter confirmed reading the scripts word for word. Plain-text copies are in the exact required paths above. They have not been independently compared with audio or YouTube captions. Anonymous page requests and metadata were confirmed, and player metadata advertises English auto-generated captions; player metadata reports the initial state as OFF_RECOMMENDED; that is not a signed-out playback, visible-content, or transcript-correction check.

## Remaining steps, in order

1. **Record the independent launch accurately.** The student reports that a roommate independently launched the app successfully on their own computer after an initial failed attempt and remediation. Preserve both stages in `docs/evidence/human-cold-run.md`. Add the actual environment, commands, route, tested README version, date, output, or feedback only if the reviewer supplies those details. A successful launch does not establish comprehensive independent verification of financial results.
2. **Check the videos while signed out.** Open each exact YouTube URL in a private/incognito browser without being signed in. Confirm the player actually plays, the video is Public or Unlisted rather than Private, and the English caption track can be selected. Check face visibility/disclosures in all three; specifically confirm Video 3 opens on the running application. Record only observed outcomes.
3. **Review transcript accuracy.** Compare each `docs/transcript-video-{1,2,3}.txt` to the actual captions/audio. Correct material finance terminology, names, tickers, units and numbers; keep what was actually spoken. Do not treat the speaking outline as a transcript or claim that an unreviewed caption is corrected.
4. **Add exact timestamp indices.** Use the player timeline and corrected transcript to note the actual start time for each required moment in each video. Do not estimate from the rehearsal outline. Add the indices and real access outcome in `docs/submission-manifest.csv`.
5. **Freeze and verify the package.** Run `./tools/capstone.ps1 test`, `./tools/capstone.ps1 links`, and `./tools/capstone.ps1 status`. Resolve missing files and broken links. The status checker is mechanical; manually confirm the play, caption, webcam and timestamps. Record the final full Git commit in the manifest, commit/push genuine evidence, and check the public files again.
6. **Submit in Brightspace.** Open the official FIN 43900 AI in Finance Capstone final assignment and verify the current upload fields/deadline. Attach the exact frozen copies of `docs/decision-memo.md`, `docs/validation-and-ai-use.md`, `docs/launch-post.md`, `docs/submission-manifest.csv`, `docs/transcript-video-1.txt`, `docs/transcript-video-2.txt`, and `docs/transcript-video-3.txt`. Enter the public repository and three YouTube links where requested; do not upload the video files. No Edition A/B artifact is required for the capstone under the published ruling. Verify each attachment/link and save the actual submission receipt.

## Open student-owned evidence

- Human launch record preserving the initial failure, remediation, and reported independent successful app launch; document the README-only path and financial-result checks only if independently established.
- Signed-out actual playback and visual confirmation, including face/disclosures and Video 3 live-app opening.
- Review/correction of each transcript against audio/captions.
- Exact timestamp indices for required evidence in all three videos.
- Final manifest fields, frozen commit and manual link results.
- Brightspace upload and actual receipt.
- The course GitHub repository does not contain the analytic-rubric file referenced by its submission architecture; check Brightspace for current criterion levels and any ranked-tier announcement. Do not infer them from the 400-point total.

The repository, AI review, reconciliation, locked experiment and personal recommendations are already recorded. An independent app launch is reported; comprehensive independent financial-result verification, caption/playback checks and Brightspace receipt are not represented as complete.
