"""Compare the two submitted pilot worksheets and check the historical case join."""

import argparse
import csv
import hashlib
import json
import re
from statistics import correlation, median
from collections import Counter
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from audit_pilot import PILOT, RESULTS, ROOT, write_csv, write_json
from pilot_ratings import DIMENSIONS, read_worksheets


NAMES = dict(zip(DIMENSIONS, ["Requirements and scope", "Acceptance criteria", "Clarity",
                              "References and constraints", "Verification guidance"], strict=True))


def plot(totals, pairs, path):
    fig, (left, right) = plt.subplots(1, 2, figsize=(12, 5.4), gridspec_kw={"width_ratios": [1, 1.15]})
    for reviewer, shift, color in (("A", -0.2, "#20566e"), ("B", 0.2, "#d68434")):
        counts = Counter(row[f"total_{reviewer}"] for row in totals if row[f"total_{reviewer}"] is not None)
        left.bar([i + shift for i in range(11)], [counts[i] for i in range(11)], width=.39,
                 label=f"Reviewer {reviewer} (n = {sum(counts.values())})", color=color)
    left.set(xticks=range(11), xlabel="Submitted total (out of 10)", ylabel="Number of specifications",
             title="Total score distribution")
    left.legend(frameon=False)
    labels, positions = [], []
    for i, dim in enumerate(DIMENSIONS):
        for j, reviewer in enumerate(("A", "B")):
            pos = 3*i+j
            counts = Counter(row[f"score_{reviewer}"] for row in pairs if row["dimension"] == dim)
            start = 0
            for score, color in enumerate(("#cbd2d6", "#e3ad67", "#316b79")):
                count = counts.get(str(score), 0)
                right.barh(pos, count, left=start, height=.85, color=color,
                           label=f"Score {score}" if pos == 0 else None)
                if count:
                    right.text(start+count/2, pos, str(count), ha="center", va="center", fontsize=9,
                               color="white" if score == 2 else "#202020")
                start += count
            labels.append(f"{NAMES[dim]}   A" if reviewer == "A" else "B")
            positions.append(pos)
    right.set(yticks=positions, yticklabels=labels, xlabel="Number of numeric scores",
              title="Scores by rubric dimension", xticks=range(0, len(totals) + 1, 5))
    right.invert_yaxis()
    right.legend(loc="lower center", bbox_to_anchor=(.5, 1.06), ncol=3, frameon=False, fontsize=9)
    for ax in (left, right):
        ax.spines[["top", "right"]].set_visible(False)
    fig.subplots_adjust(left=.065, right=.975, bottom=.22, top=.77, wspace=.68)
    fig.suptitle(f"Pilot worksheet scores across {len(totals)} specifications", fontsize=16, y=.98)
    fig.text(.065, .065, "Each specification contributes one submission per reviewer. Bars show the original v0.1 scores before reconciliation.", fontsize=10)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=150, facecolor="white")
    plt.close(fig)


def historical_case_rows(frozen, s05):
    s02 = json.loads((RESULTS / "s02_baseline_check.json").read_bytes())
    s17 = json.loads((RESULTS / "s17_case_findings.json").read_bytes())
    with (ROOT / "annotations/s02_followup_review_ayman.csv").open(newline="") as f:
        decisions = list(csv.DictReader(f))
    by_sha = {r["commit_sha"]: r for r in decisions}
    if len(by_sha) != len(decisions):
        raise ValueError("Duplicate S02 commit in the coding sheet")
    with (RESULTS / "s02_path_review_queue.csv").open(newline="") as f:
        for r in csv.DictReader(f):
            if by_sha[r["commit_sha"]]["classification"] != r["classification"]:
                raise ValueError(f"S02 queue disagrees with the coding sheet for {r['commit_sha']}")
    events = {"A": set(), "C": set()}
    for r in decisions:
        label = r["classification"]
        if label == "B":
            continue
        event = re.match(r"Event (E\d+)\b", r["reason"])
        if label not in events or not event:
            raise ValueError(f"Expected an event ID and A/B/C classification for {r['commit_sha']}")
        events[label].add(event[1])
    if (events["A"] & events["C"] or len(events["A"]) != s02["confirmed_public_corrections"]
            or len(events["C"]) != s02["ambiguous_public_events"]):
        raise ValueError("S02 event coding disagrees with the window summary")

    s12 = json.loads((ROOT / "annotations/s12_baseline.json").read_bytes())
    review_dir = ROOT / "results/pilot_reviews"
    with (review_dir / "s12_history_screen.csv").open(newline="") as f:
        candidates = {r["commit"] for r in csv.DictReader(f)
                      if r["feature_paths"] or r["signal_paths"] or r["message_signal"] == "1"}
    with (review_dir / "s12_public_screen.csv").open(newline="") as f:
        candidates.update(r["url"] for r in csv.DictReader(f) if r["signals"])
    with (ROOT / "annotations/s12_followup_codex.csv").open(newline="") as f:
        decisions = list(csv.DictReader(f))
    if (not candidates or {r["record"] for r in decisions} != candidates
            or len(decisions) != len(candidates)):
        raise ValueError("S12 candidate register and decisions disagree")
    event_ids = {"A": set(), "C": set()}
    for r in decisions:
        label = r["classification"]
        if label not in {"A", "B", "C"} or not r["reason"].strip():
            raise ValueError("Invalid S12 decision")
        if label in event_ids:
            if not r["event_id"].strip():
                raise ValueError("Missing distinct S12 event identifier")
            event_ids[label].add(r["event_id"])
    if event_ids["A"] & event_ids["C"]:
        raise ValueError("Conflicting S12 event labels")
    s12_window = dict(s12, confirmed_public_corrections=len(event_ids["A"]),
                      ambiguous_public_events=len(event_ids["C"]))

    rows = []
    for record, digest, window, status in (
        (s02, s02["baseline_sha256"], s02, "targeted public screen"),
        (s05, s05["text_sha256"], s05, "public integration screen; outcome exposure"),
        (s12, s12["text_sha256"], s12_window, s12["outcome_review"]),
        (s17, s17["baseline_sha256"], s17["followup"], s17["decision"]),
    ):
        key = record["review_id"]
        score = frozen[key]
        if digest != score["text_sha256"] or record.get("file_url_sha16", score["file_url_sha16"]) != score["file_url_sha16"]:
            raise ValueError(f"Historical baseline differs from frozen text for {key}")
        row = {k: score[k] for k in ("review_id", "file_url_sha16", "text_sha256", "rubric_version", *DIMENSIONS, "total")}
        row["status"] = status
        row.update({k: window[k] for k in ("start_exclusive", "end_inclusive", "confirmed_public_corrections", "ambiguous_public_events")})
        rows.append(row)
    return rows


def spearman_check(scores, counts):
    """Compute Pearson correlation of average ranks, including ties."""
    def ranks(values):
        groups = {}
        for rank, value in enumerate(sorted(values), start=1):
            groups.setdefault(value, []).append(rank)
        return [sum(groups[value]) / len(groups[value]) for value in values]

    x, y = ranks(scores), ranks(counts)
    defined = len(set(x)) > 1 and len(set(y)) > 1
    return {"scores": scores, "corrections": counts, "score_ranks": x, "correction_ranks": y,
            "rho": correlation(x, y) if defined else None,
            "status": "defined" if defined else "undefined: insufficient rank variation"}


def main(out, figure, draft):
    manifest = json.loads((PILOT / "manifest.json").read_bytes())["specs"]
    ids = {s["review_id"] for s in manifest}
    ratings = read_worksheets(PILOT, ids)
    forms = ratings["worksheets"]
    labels = {}
    for r in ("A", "B"):
        labels[r] = {row["review_id"]: row["final_label"] for row in json.loads((PILOT / f"reviewer_{r}.json").read_bytes())}
    totals, pairs, draft_rows = [], [], []
    for spec in manifest:
        key = spec["review_id"]
        digest = hashlib.sha256((PILOT / f"{key}.md").read_bytes()).hexdigest()
        if digest != spec["text_sha256"]:
            raise ValueError(f"Reading copy changed for {key}")
        identity = {k: spec[k] for k in ("review_id", "file_url_sha16", "text_sha256")}
        total = dict(identity)
        for r in ("A", "B"):
            total[f"total_{r}"] = forms[r]["complete_numeric_totals"].get(key)
            total[f"label_{r}"] = labels[r][key]
        mismatches = []
        draft_row = {**identity, "rubric_version": "0.1"}
        for dim in DIMENSIONS:
            row = {**identity, "dimension": dim}
            for r in ("A", "B"):
                cell = forms[r]["recorded_dimensions"].get(key, {}).get(dim, {})
                if cell and cell["rubric_version"] != "0.1":
                    raise ValueError(f"Unexpected rubric version for {key} / {r} / {dim}")
                evidence = cell.get("evidence_by_source", {})
                row[f"score_{r}"] = cell.get("score", "")
                row[f"reason_{r}"] = evidence.get("markdown") or evidence.get("json", "")
            numeric = all(row[f"score_{r}"] in ("0", "1", "2") and row[f"reason_{r}"] for r in ("A", "B"))
            row["comparison"] = "unpaired"
            if numeric:
                row["comparison"] = "match" if row["score_A"] == row["score_B"] else "disagree"
            if row["comparison"] != "match":
                mismatches.append(dim)
            draft_row[dim] = row["score_A"] if row["comparison"] == "match" else ""
            pairs.append(row)
        draft_rows.append({**draft_row, "team_rationale_or_reopened_cells": "", "confirmed_by": "", "confirmed_on": ""})
        total["dimensions_to_review"] = ", ".join(mismatches)
        totals.append(total)

    result = json.loads((RESULTS / "s05_30day_result.json").read_bytes())
    case = next(c for c in json.loads((RESULTS / "verified_history.json").read_bytes())["cases"]
                if c["review_id"] == result["review_id"])
    row = next(t for t in totals if t["review_id"] == result["review_id"])
    if (row["file_url_sha16"] != result["file_url_sha16"] or case["file_url_sha16"] != row["file_url_sha16"]
            or row["text_sha256"] != case["snapshot_sha256"] or case["baseline_status"] != "verified_pre_code"
            or result["baseline"] != case["first_revision"] or case["first_git_blob"] != case["snapshot_git_blob"]):
        raise ValueError("The recorded outcome and graded pre-code revision do not match")
    with (ROOT / "annotations/pilot_consensus_v1.0.csv").open(newline="", encoding="utf-8") as f:
        frozen_rows = list(csv.DictReader(f))
    frozen = {r["review_id"]: r for r in frozen_rows}
    if set(frozen) != ids or len(frozen_rows) != len(ids):
        raise ValueError("Frozen score sheet does not match the pilot manifest")
    for spec in manifest:
        approved = frozen[spec["review_id"]]
        if (any(approved[k] != spec[k] for k in ("file_url_sha16", "text_sha256"))
                or approved["rubric_version"] != "1.0" or approved["source_rubric_version"] != "0.1"
                or any(approved[d] not in ("0", "1", "2") for d in DIMENSIONS)
                or sum(int(approved[d]) for d in DIMENSIONS) != int(approved["total"])):
            raise ValueError(f"Invalid frozen score or baseline for {spec['review_id']}")
    approved = frozen[row["review_id"]]
    join = {**row, **{k: result[k] for k in ("baseline", "pr_url", "days", "start_exclusive", "end_inclusive",
            "confirmed_public_corrections", "ambiguous_public_events", "common_study_window_adopted")},
            "submitted_rubric_version": "0.1", "frozen_rubric_version": approved["rubric_version"],
            "frozen_consensus_score": int(approved["total"]),
            "frozen_dimensions": {d: int(approved[d]) for d in DIMENSIONS},
            "adjudication_note": "AI assistance on two disputed S05 cells followed prior outcome exposure. Use as a descriptive feasibility case."}
    join["disputed_dimensions_at_submission"] = join.pop("dimensions_to_review")
    out.mkdir(parents=True, exist_ok=True)
    write_csv(out / "paired_dimensions.csv", pairs, list(pairs[0]))
    write_csv(out / "submitted_totals.csv", totals, list(totals[0]))
    write_json(out / "s05_provisional_join.json", join)
    historical = historical_case_rows(frozen, join)
    write_csv(out / "historical_case_results.csv", historical, list(historical[0]))
    screened = [r for r in historical if r["confirmed_public_corrections"] is not None]
    scores = [int(r["total"]) for r in screened]
    confirmed = [r["confirmed_public_corrections"] for r in screened]
    inclusive = [r["confirmed_public_corrections"] + r["ambiguous_public_events"] for r in screened]
    write_json(out / "paper_statistics.json", {
        "pilot_n": len(frozen), "median_frozen_score": median(int(r["total"]) for r in frozen.values()),
        "original_matches": dict(Counter(r["dimension"] for r in pairs if r["comparison"] == "match")),
        "full_credit_frozen": {d: sum(r[d] == "2" for r in frozen.values()) for d in DIMENSIONS},
        "screened_case_order": [r["review_id"] for r in screened],
        "rq1_observed": spearman_check(scores, confirmed),
        "sensitivity_all_reviewed_ambiguous_counted": spearman_check(scores, inclusive),
    })
    plot(totals, pairs, figure)
    if draft:
        # A team's working copy can only be created once. Routine reruns never write here.
        with draft.open("x", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(draft_rows[0]), lineterminator="\n")
            writer.writeheader()
            writer.writerows(draft_rows)
    print(dict(Counter(row["comparison"] for row in pairs)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "results/pilot_reviews")
    parser.add_argument("--figure", type=Path, default=ROOT / "figures/pilot_reviewer_scores.png")
    parser.add_argument("--initialize-draft", type=Path, help="create a new editable sheet with exact matches prefilled")
    args = parser.parse_args()
    main(args.out, args.figure, args.initialize_draft)
