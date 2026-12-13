"""Replay the S12 feature-path and changed-line screen in a local upstream clone."""

import argparse
import csv
import hashlib
import json
import re
import subprocess
from pathlib import Path

START = "b66889aaa8e11ca528f2779e6c91c78eb63f8eaf"
END = "5ebd3cbe78ddad669250f9df7615f3f1e2f3eaf3"
PROPOSAL = "2f83e72303299e67e11093ab1a7fab552cec0988"
SPEC = "openspec/changes/auto-scroll-selected-session-card/specs/session-card-selection/spec.md"
ARCHIVE = SPEC.replace("changes/", "changes/archive/2026-05-03-")
LIVE = "openspec/specs/session-card-selection/spec.md"
CLIENT = "packages/client/src/"
PATHS = {SPEC, ARCHIVE, LIVE} | {CLIENT + suffix for suffix in (
    "lib/session-list-scroll.ts", "lib/__tests__/session-list-scroll.test.ts",
    "components/SessionCard.tsx", "components/SessionList.tsx",
    "components/__tests__/SessionList.scroll.test.tsx")}
TERMS = re.compile(r"scrollIntoView|auto[- ]?scroll|deep[- ]?link|scrollFingerprint|"
                   r"data-session-id|selectedCardScroll|session-list-scroll|"
                   r"session-card-selection|background re-?sort|selected.{0,18}scroll|scroll.{0,18}select", re.I)


def git(repo, *args):
    return subprocess.check_output(["git", "--no-replace-objects", "-C", str(repo), *args])


def screen(repo, destination):
    packet = Path(__file__).resolve().parents[1] / "output/rubric_pilot/1a843dcb5c37/S12.md"
    for rev, path in [(PROPOSAL, SPEC), (START + "^", SPEC), (START, ARCHIVE), (END, ARCHIVE)]:
        if git(repo, "show", rev + ":" + path) != packet.read_bytes():
            raise ValueError(f"Scored bytes differ at {rev}:{path}")
    revisions = git(repo, "log", "--reverse", "--topo-order", "--format=%H%x09%P%x09%s",
                    START + ".." + END).decode().splitlines()
    with destination.open("w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(["commit", "parent_count", "subject", "feature_paths", "signal_paths", "message_signal"])
        for revision in revisions:
            sha, parents, subject = revision.split("\t", 2)
            # Inspect the integration diff against parent one, including merges.
            args = [parents.split()[0], sha]
            names = git(repo, "diff", "--no-renames", "--name-only", *args).decode().splitlines()
            patch = git(repo, "diff", "--no-renames", "--no-ext-diff", "--no-textconv",
                        "--unified=0", *args).decode(errors="replace")
            signals = set()
            for line in patch.splitlines():
                if line.startswith("diff --git "):
                    path = line.partition(" b/")[2]
                elif line.startswith(("+", "-")) and not line.startswith(("+++", "---")) and TERMS.search(line):
                    signals.add(path)
            message = git(repo, "show", "-s", "--format=%B", sha).decode(errors="replace")
            writer.writerow([sha, len(parents.split()), subject, ";".join(sorted(PATHS.intersection(names))),
                             ";".join(sorted(signals)), int(bool(TERMS.search(message)))])
    print(f"{len(revisions)} commits; baseline SHA-256 {hashlib.sha256(packet.read_bytes()).hexdigest()}")


def public_screen(cache, destination, fetch):
    from s05_window import PublicRecords

    source = PublicRecords(cache, fetch, repository="BlackBeltTechnology/pi-agent-dashboard")
    start, end = "2026-05-03T22:54:54Z", "2026-06-02T22:54:54Z"
    items = {}
    for event in ("merged", "created", "closed", "updated"):
        for item in source.search("s12-" + event, f"{event}:2026-05-03..2026-06-02"):
            items[item["number"]] = item

    terms = re.compile(TERMS.pattern + r"|session[- ]card|session[- ]list|selected[- ]card", re.I)
    def row(item, kind, title, dates):
        matches = terms.finditer(title + " " + (item.get("body") or ""))
        signals = ";".join(sorted({match.group().lower() for match in matches}))
        return [item["html_url"], kind, title, json.dumps(dates, sort_keys=True), signals]

    with destination.open("w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(["url", "kind", "title", "in_window_timestamps", "signals"])
        for _, item in sorted(items.items()):
            dates = {key: item.get(key + "_at") for key in ("created", "closed", "updated")}
            dates["merged"] = item.get("pull_request", {}).get("merged_at")
            dates = {k: v for k, v in dates.items() if v and start < v <= end}
            if dates:
                kind = "PR" if "pull_request" in item else "issue"
                writer.writerow(row(item, kind, item["title"], dates))
        for location in ("issues", "pulls"):
            for comment in source.comments("s12-" + location, location, start, end):
                writer.writerow(row(comment, location + " comment", "", {"created": comment["created_at"]}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--public-cache", type=Path, help="Cache for public issue/PR API responses")
    parser.add_argument("--public-output", type=Path, help="Write the public-record screen CSV")
    parser.add_argument("--fetch-public", action="store_true", help="Fetch missing public API responses")
    args = parser.parse_args()
    if bool(args.public_cache) != bool(args.public_output) or (args.fetch_public and not args.public_cache):
        parser.error("Use --public-cache with --public-output to replay or fetch discussion records.")
    if args.public_cache:
        public_screen(args.public_cache, args.public_output, args.fetch_public)
    screen(args.repo, args.output)
