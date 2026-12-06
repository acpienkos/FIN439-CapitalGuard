"""Read-only preflight. Never executes a financial case or uploads evidence."""
from argparse import ArgumentParser
import csv
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path
import re
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

ROOT = Path(__file__).resolve().parents[1]
REPO_PATH = "/acpienkos/FIN439-CapitalGuard"
MANIFEST_ROWS = (
    "Repository", "Visible executed output", "Decision memo", "Validation and AI use",
    "Video 1", "Transcript Video 1", "Video 2", "Transcript Video 2", "Video 3",
    "Transcript Video 3", "Launch post", "AI component and validation",
    "Research evolution", "Optional deployed output",
)
VIDEO_LIMITS = {"Video 1": 6 * 60, "Video 2": 10 * 60, "Video 3": 8 * 60}
REQUIRED_FILES = (
    "README.md", "requirements-lock.txt", "docs/decision-memo.md", "docs/validation-and-ai-use.md",
    "docs/launch-post.md", "docs/visible-output.json", "docs/locked-prediction.md",
    "docs/evidence/locked-before.json", "docs/evidence/locked-after.json",
)
VIDEO_ID = re.compile(r"[A-Za-z0-9_-]{11}")


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def acceptable_link(item, url):
    try:
        parsed = urlsplit(url)
        if parsed.scheme != "https" or parsed.username or parsed.password or parsed.port:
            return False
    except ValueError:
        return False
    if item in VIDEO_LIMITS:
        if parsed.netloc == "youtu.be":
            return not parsed.query and bool(VIDEO_ID.fullmatch(parsed.path.strip("/")))
        if parsed.netloc in {"www.youtube.com", "youtube.com"} and parsed.path == "/watch":
            parameters = parse_qs(parsed.query)
            videos = parameters.get("v", [])
            return set(parameters) == {"v"} and len(videos) == 1 and bool(VIDEO_ID.fullmatch(videos[0]))
        return False
    if parsed.netloc != "github.com" or parsed.query:
        return False
    if item == "Repository":
        return parsed.path.rstrip("/") == REPO_PATH
    return bool(re.fullmatch(re.escape(REPO_PATH) + r"/(?:blob|tree)/[0-9a-fA-F]{40}/[^?#]+", parsed.path))


def elapsed_seconds(text):
    match = re.fullmatch(r"(\d{1,2}):([0-5]\d)", text)
    return int(match[1]) * 60 + int(match[2]) if match else None


def probe(url):
    parsed = urlsplit(url)
    if parsed.netloc == "youtu.be":
        url = "https://www.youtube.com/watch?v=" + parsed.path.strip("/")
    try:
        request = Request(url, headers={"User-Agent": "CapitalGuard-read-only-link-check"})
        with build_opener(NoRedirect()).open(request, timeout=10) as response:
            return f"HTTP {response.status}"
    except HTTPError as error:
        return f"HTTP {error.code}"
    except (URLError, TimeoutError, OSError):
        return "network unavailable"


def dependency_check():
    ok = sys.version_info[:2] == (3, 13)
    print(f"Python {sys.version.split()[0]} (lock targets Windows x64 Python 3.13)")
    count = 0
    for line in (ROOT / "requirements-lock.txt").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        name, expected = line.split("==", 1)
        try:
            actual = version(name)
        except PackageNotFoundError:
            actual = "missing"
        if actual != expected:
            print(f"CHECK {name}: installed {actual}; require {expected}")
            ok = False
        count += 1
    print(f"Checked {count} pinned package versions.")
    return 0 if ok else 1


def submission_check(links=False):
    remaining = []
    for name in REQUIRED_FILES:
        path = ROOT / name
        if not path.is_file() or not path.stat().st_size:
            remaining.append(f"Missing local file: {name}")
    with (ROOT / "docs/submission-manifest.csv").open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        columns = {"item", "status", "location", "title", "duration_or_as_of",
                   "timestamp_index", "access_checked", "frozen_commit", "notes"}
        if reader.fieldnames is None or set(reader.fieldnames) != columns:
            print("OPEN  Manifest columns are invalid.")
            return 1
        rows = list(reader)
    if len(rows) != len(MANIFEST_ROWS) or {row["item"] for row in rows} != set(MANIFEST_ROWS) or any(
        None in row or None in row.values() for row in rows
    ):
        print("OPEN  Manifest rows or CSV escaping are invalid.")
        return 1

    for row in rows:
        item = row["item"]
        if item in {"Research evolution", "Optional deployed output"}:
            continue
        url = row["location"].strip()
        if not acceptable_link(item, url):
            remaining.append(f"{item}: add the required canonical public or frozen link")
        elif links:
            status = probe(url)
            print(f"{item}: {status}")
            if status != "HTTP 200":
                remaining.append(f"{item}: unsigned link check returned {status}")
        if row["status"].strip().lower() != "final":
            remaining.append(f"{item}: final evidence status is pending")
        if row["access_checked"].strip().lower() != "yes":
            remaining.append(f"{item}: record actual access verification")
        if not row["title"].strip():
            remaining.append(f"{item}: record the actual title")
        if not re.fullmatch(r"[0-9a-fA-F]{40}", row["frozen_commit"].strip()):
            remaining.append(f"{item}: record the full frozen commit")
        if item in VIDEO_LIMITS:
            duration = elapsed_seconds(row["duration_or_as_of"].strip())
            if duration is None or not 0 < duration <= VIDEO_LIMITS[item]:
                remaining.append(f"{item}: record a valid actual duration (M:SS)")
            if not row["timestamp_index"].strip():
                remaining.append(f"{item}: add actual timestamp indices")
    for issue in remaining:
        print("OPEN  " + issue)
    print(f"{len(remaining)} mechanical checks remain open. Reviewers must still verify genuine evidence and play each video signed out.")
    return 1 if remaining else 0


def main():
    parser = ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--dependencies", action="store_true")
    group.add_argument("--links", action="store_true")
    args = parser.parse_args()
    return dependency_check() if args.dependencies else submission_check(args.links)


if __name__ == "__main__":
    raise SystemExit(main())
