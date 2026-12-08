# GitHub publication preflight

This is a historical development checklist. Its independent-launch requirement is superseded by the later student report that a roommate independently launched the app successfully. That report does not establish a README-only run or comprehensive independent verification of financial results; see [the current human launch record](evidence/human-cold-run.md).

Use a private repository with the instructional-team access named in Brightspace, unless the student selects public visibility. The repository contains first-party public filing excerpts, aggregate historical case references, deterministic synthetic portfolio inputs, and course-derived code and prose. No restricted raw Yahoo/ALFRED data, document archive, review response, identity-linked account data or secret is required. The student name is present in the course ownership disclosure. Confirm visibility before publishing it.

GitHub CLI was not found on PATH or at the standard GitHub CLI installation locations checked. Authentication could not be checked through `gh`. Use [GitHub’s new repository page](https://github.com/new) to create an **empty** repository with the chosen visibility. Then push the known local branch with Git:

```powershell
# Run from the CapitalGuard repository root.
git status --short
git remote add origin <empty-repository-URL>
git push -u origin main
```

If Git is absent from PATH, use PowerShell's call operator and the installed `C:/Program Files/Git/cmd/git.exe`. Confirm the capstone commit and grant and verify grader access. Do not paste a token into a remote URL. Add the prediction only after the student writes it with AI off. Keep screenshots local under `review-screenshots/`; the README launch and frozen output provide the portable evidence.

## Release review boundary

The development commit could be published as a baseline, with draft status visible. This preflight predates the completed source reconciliation, actual model challenge, locked experiment, approved recommendations and uploaded videos. Final submission checks still include video/transcript review and frozen link/access verification; the later independent app launch is recorded separately and is not comprehensive financial-result verification.
