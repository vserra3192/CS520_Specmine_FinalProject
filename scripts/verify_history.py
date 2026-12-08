"""Rebuild the two pilot case checks from pinned Git objects and the local PR layer."""

import argparse
import csv
import hashlib
import json
import subprocess
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from audit_pilot import PILOT, RESULTS, ROOT, keyed, records, write_csv, write_json


def git(repo, *args):
    return subprocess.check_output(
        ["git", "--no-replace-objects", "-C", str(repo), *args], text=True, encoding="utf-8"
    ).rstrip("\n")


def blob(repo, revision, path):
    return git(repo, "ls-tree", "--format=%(objectname)", revision, "--", path)


def changes(repo, revision):
    # Comparing trees by name avoids rename heuristics and needs no source blobs.
    return git(repo, "diff-tree", "-r", "--no-renames", "--no-commit-id", "--name-only",
               revision + "^1", revision).splitlines()


def utc(value):
    return datetime.fromisoformat(value).astimezone(timezone.utc).isoformat().replace("+00:00", "Z")


def check_case(repo, case, spec):
    if (case["file_url_sha16"], case["repo_name"]) != (spec["file_url_sha16"], spec["repo_name"]):
        raise ValueError(f"Manifest mismatch for {case['review_id']}")
    filters = [("repo_name", "=", case["repo_name"]), ("pr_number", "=", case["pr_number"])]
    prs = records("pull_requests", "tool merged_at base_branch touches_code", filters)
    pr_paths = records("pr_files", "tool file_path is_code", filters)
    path, code = spec["file_path"], case["implementation_path"]
    if not any(p["merged_at"] == case["merged_at"] and p["base_branch"] == case["base_branch"]
               and p["touches_code"] and {path, code} <= {f["file_path"] for f in pr_paths if f["tool"] == p["tool"]}
               for p in prs):
        raise ValueError(f"PR changeset does not support {case['pr_url']}")
    first, second, merge = (case[k] for k in ("first_revision", "next_revision", "merge_sha"))
    if git(repo, "rev-parse", second + "^1") != first or blob(repo, first + "^1", path):
        raise ValueError(f"Recorded parentage or first introduction differs for {path}")
    raw = (PILOT / (spec["review_id"] + ".md")).read_bytes()
    packet_blob = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
    before, after = blob(repo, first, path), blob(repo, second, path)
    first_paths, next_paths = changes(repo, first), changes(repo, second)
    if not before or packet_blob != after or after != blob(repo, merge, path) or code not in next_paths:
        raise ValueError(f"Snapshot or implementation diff disagrees for {path}")
    if case["baseline_status"] == "verified_pre_code":
        expected = {path, str(Path(path).parent / "checklists/requirements.md"), ".specify/feature.json"}
        code_introduced_by_child = not blob(repo, first, code) and bool(blob(repo, second, code))
        if set(first_paths) != expected or before != packet_blob or not code_introduced_by_child:
            raise ValueError("Expected a specification-only predecessor with matching content")
        git(repo, "merge-base", "--is-ancestor", second, merge)
    elif case["baseline_status"] == "first_recorded_with_code":
        if code not in first_paths or before == after or path not in next_paths:
            raise ValueError("Expected co-introduction and a later spec edit")
        if git(repo, "rev-parse", second + "^{tree}") != git(repo, "rev-parse", merge + "^{tree}"):
            raise ValueError("Squash merge tree differs from reviewed PR head")
    else:
        raise ValueError(f"Unknown baseline status {case['baseline_status']}")
    first_at, second_at = (utc(git(repo, "log", "-1", "--format=%cI", s)) for s in (first, second))
    if not first_at <= second_at <= case["merged_at"]:
        raise ValueError("Commit and PR chronology disagree")
    if "review_at" in case and not first_at < case["review_at"] < second_at:
        raise ValueError("Inline review must precede the corresponding change")
    return {**case, "first_at": first_at, "next_at": second_at, "spec_path": path,
            "snapshot_sha256": hashlib.sha256(raw).hexdigest(), "snapshot_git_blob": packet_blob,
            "first_git_blob": before, "next_git_blob": after, "first_changed_paths": first_paths,
            "next_changed_paths": next_paths}


def screen_history(repo, case):
    start, end = case["merge_sha"], case["history_tip"]
    git(repo, "merge-base", "--is-ancestor", start, end)
    interval = f"{start}..{end}"
    prefixes = tuple(case["screened_prefixes"])
    with (ROOT / "annotations/s05_followup_review.csv").open(encoding="utf-8", newline="") as f:
        decisions = keyed(list(csv.DictReader(f)), "commit_sha")
    rows = []
    seen = set()
    for commit in git(repo, "rev-list", "--reverse", "--topo-order", "--no-merges",
                      "--ancestry-path", interval).splitlines():
        at, subject = git(repo, "log", "-1", "--format=%cI%x09%s", commit).split("\t", 1)
        paths = [p for p in changes(repo, commit) if p.startswith(prefixes)]
        time = utc(at)
        in_screen = time > case["merged_at"] and bool(paths)
        decision = decisions.get(commit, {})
        if in_screen != bool(decision):
            raise ValueError(f"Path/time screen and event review disagree for {commit}")
        if decision:
            if decision["classification"] not in {"A", "B", "C"} or not decision["reason"] or not decision["uncertainty"]:
                raise ValueError(f"Incomplete change classification for {commit}")
            seen.add(commit)
        rows.append({"review_id": case["review_id"], "file_url_sha16": case["file_url_sha16"],
                     "implementation_pr": case["pr_url"], "merged_at": case["merged_at"],
                     "commit_sha": commit, "committed_at": time, "subject": subject,
                     "matched_paths": json.dumps(paths, ensure_ascii=False),
                     "screen": "reviewed" if in_screen else "outside_path_or_time_screen",
                     "change_url": f"https://github.com/{case['repo_name']}/commit/{commit}", **decision})
    if seen != decisions.keys():
        raise ValueError("Event register contains a commit outside the bounded history")
    # The provider package moved during this period. Check name AND object ID at both locations.
    move = "8c24363c8255e9d09ed58416d8d655c7215bc326"
    def provider_objects(revision, folder):
        tree = git(repo, "ls-tree", "-r", "--format=%(objectname)%x09%(path)", revision, "--", folder)
        return {p.removeprefix(folder): oid for oid, p in (line.split("\t") for line in tree.splitlines())}

    old = provider_objects(move + "^1", "libs/backend/mailing/src/providers/")
    new = provider_objects(move, "packages/backend-mailing/src/providers/")
    if not old or old != new:
        raise ValueError("Provider move is not byte-preserving")
    class_counts = Counter(d["classification"] for d in decisions.values())
    summary = {"tip": end, "tip_committed_at": utc(git(repo, "log", "-1", "--format=%cI", end)),
               "descendant_commits_including_merges": int(git(repo, "rev-list", "--ancestry-path", "--count", interval)),
               "nonmerge_descendants_screened": len(rows), "reviewed_changes": len(seen),
               "event_classes_in_screen": {category: class_counts[category] for category in ("A", "B", "C")},
               "identical_provider_blobs_across_move": old, "primary_correction_count": None}
    return rows, summary


def main(badman, dreamboard, out):
    reviews = json.loads((ROOT / "annotations/implementation_reviews.json").read_bytes())
    cases = keyed(reviews["cases"], "review_id")
    specs = keyed(json.loads((PILOT / "manifest.json").read_bytes())["specs"], "review_id")
    verified = [check_case(repo, cases[key], specs[key])
                for key, repo in (("S05", badman), ("S13", dreamboard))]
    rows, counts = screen_history(badman, cases["S05"])
    out.mkdir(parents=True, exist_ok=True)
    write_json(out / "verified_history.json", {"provenance": reviews["provenance"],
                                               "cases": verified, "s05_screen": counts})
    write_csv(out / "s05_history_screen.csv", rows,
              "review_id file_url_sha16 implementation_pr merged_at commit_sha committed_at subject "
              "matched_paths screen change_url classification reason uncertainty additional_evidence".split())
    print(f"Verified {len(verified)} PRs. Screened {len(rows)} non-merge descendants in S05, "
          f"reviewed {counts['reviewed_changes']} changes in the specified paths.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--badman", type=Path, required=True, help="local Badman Git repository")
    parser.add_argument("--dreamboard", type=Path, required=True, help="local Dreamboard Git repository")
    parser.add_argument("--out", type=Path, default=RESULTS)
    args = parser.parse_args()
    main(args.badman, args.dreamboard, args.out)
