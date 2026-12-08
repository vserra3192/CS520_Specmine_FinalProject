"""Audit SpecMine and the saved CS 520 pilot. Writes derived tables only."""

import argparse
import csv
import gzip
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import pyarrow.parquet as pq

from pilot_ratings import read_worksheets


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
PILOT = ROOT / "output/rubric_pilot/1a843dcb5c37"
RESULTS = ROOT / "results/pilot_audit"


def records(name, columns, filters=None):
    return pq.read_table(DATA / f"{name}.parquet", columns=columns.split(), filters=filters).to_pylist()


def keyed(rows, key):
    index = {r[key]: r for r in rows}
    if len(index) != len(rows):
        raise ValueError(f"Expected unique {key} values")
    return index


def sha256_file(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def write_json(path, obj):
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def write_csv(path, rows, fields):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def parquet_inventory():
    inventory = {}
    sql = (ROOT / "schema.sql").read_text()
    for path in sorted(DATA.glob("*.parquet")):
        pf = pq.ParquetFile(path)
        actual = {f.name: str(f.type) for f in pf.schema_arrow}
        declaration = re.search(r"CREATE TABLE \x60" + re.escape(path.stem)
                                + r"\x60 \((.*?)\) DEFAULT", sql, re.DOTALL)
        if declaration is None:
            raise ValueError(f"Missing SQL schema for {path.stem}")
        documented = set(re.findall(r"^\s*\x60([^\x60]+)\x60", declaration[1], re.MULTILINE))
        inventory[path.stem] = {
            "rows": pf.metadata.num_rows, "columns": actual, "sha256": sha256_file(path),
            "parquet_only_columns": sorted(actual.keys() - documented),
            "sql_only_columns": sorted(documented - actual.keys()),
        }
    return inventory


def inspect_text(filename, metadata, key, text_key, shared, candidates=None):
    """Check each JSONL row against the actual Parquet row and its content digest."""
    path = ROOT / filename
    ids, repos, labels, schemas = set(), set(), Counter(), Counter()
    candidates = candidates or {}
    matched = set()
    with gzip.open(path, "rt", encoding="utf-8") as stream:
        for line_no, line in enumerate(stream, 1):
            r = json.loads(line)
            identifier = r[text_key]
            if identifier in ids or identifier not in metadata:
                raise ValueError(f"{filename}:{line_no}: duplicate or unknown {identifier}")
            ids.add(identifier)
            meta = metadata[identifier]
            content = r["content"]
            if not isinstance(content, str) or not content.strip():
                raise ValueError(f"{filename}:{line_no}: missing text")
            raw = content.encode()
            digest = hashlib.sha256(raw).hexdigest()
            if (digest != meta["file_content_sha"] or len(raw) != meta["file_content_bytes"]
                    or any(r[f] != meta[f] for f in shared)):
                raise ValueError(f"{filename}:{line_no}: metadata/content mismatch")
            schemas[tuple(sorted(r))] += 1
            repos.add(r["repo_name"])
            labels[r[key]] += 1
            if identifier in candidates:
                c = candidates[identifier]
                if (digest != c["text_sha256"] or digest != c["file_content_sha"]
                        or raw != (PILOT / (c["review_id"] + ".md")).read_bytes()
                        or any(c[f] != r[f] for f in shared)
                        or c["file_url"] != meta["file_url"]
                        or c["content_fetched_at"] != meta["content_fetched_at"]):
                    raise ValueError(f"Saved pilot copy disagrees for {c['review_id']}")
                matched.add(identifier)
    available = {k for k, r in metadata.items() if r["content_fetch_status"] == "done"}
    if ids != available or matched != set(candidates):
        raise ValueError(f"Incomplete {filename} or pilot correspondence")
    return {"rows": len(ids), "repositories": len(repos), "labels": dict(labels),
            "matched_metadata_and_content_hash": len(ids), "metadata_without_text": len(metadata) - len(ids),
            "metadata_content_status": dict(Counter(r["content_fetch_status"] for r in metadata.values())),
            "schemas": [{"fields": list(s), "rows": n} for s, n in sorted(schemas.items())],
            "pilot_copies_matched": len(matched), "sha256": sha256_file(path)}


def screen_prs(specs, candidates):
    prs = records("pull_requests", "repo_name tool pr_number title is_merged created_at merged_at "
                  "head_branch base_branch n_code_outside touches_code files_status n_files")
    by_table_key = {(p["repo_name"], p["tool"], p["pr_number"]): p for p in prs}
    if len(by_table_key) != len(prs):
        raise ValueError("Nonunique tool/repository/PR rows")
    by_project_pr = defaultdict(list)
    for p in prs:
        by_project_pr[p["repo_name"], p["pr_number"]].append(p)

    paths = {(r["repo_name"], r["file_path"]): r for r in candidates.values()}
    files = records("pr_files", "repo_name tool pr_number file_path change_status is_spec",
                    [("file_path", "in", sorted({p for _, p in paths}))])
    leads = []
    for f in files:
        c = paths.get((f["repo_name"], f["file_path"]))
        if c is None:
            continue
        p = by_table_key[f["repo_name"], f["tool"], f["pr_number"]]
        branch = specs[c["file_url_sha16"]]["feature_branch"]
        leads.append({**p, **f, "review_id": c["review_id"], "file_url_sha16": c["file_url_sha16"],
                      "feature_branch_exact": bool(branch and branch == p["head_branch"]),
                      "pr_url": f"https://github.com/{p['repo_name']}/pull/{p['pr_number']}"})
    links = records("spec_links", "spec_url_sha16 rel provenance target",
                    [("spec_url_sha16", "in", sorted(candidates))])
    for link in links:
        c = candidates[link["spec_url_sha16"]]
        link.update(review_id=c["review_id"], repo_name=c["repo_name"])
        match = re.fullmatch(r"#(\d+)", link["target"]) if link["rel"] == "pr" else None
        if match:
            hits = by_project_pr.get((c["repo_name"], int(match[1])), [])
            link["same_repo_pr_in_release"] = bool(hits)
    return prs, leads, links


def main(out):
    manifest = json.loads((PILOT / "manifest.json").read_bytes())
    candidates = keyed(manifest["specs"], "file_url_sha16")
    ids = set(keyed(manifest["specs"], "review_id"))
    settings = manifest["settings"]
    fingerprint = hashlib.sha256(json.dumps(
        {"settings": settings, "manifest": manifest["specs"]}, sort_keys=True).encode()).hexdigest()[:12]
    if fingerprint != PILOT.name or len(ids) != settings["count"]:
        raise ValueError("Pilot manifest has changed; audit its lineage before proceeding")

    specs = keyed(records("spec_files", "file_url_sha16 file_url repo_name file_path spec_role spec_tool "
                          "file_content_sha file_content_bytes content_fetch_status content_fetched_at "
                          "file_first_commit_at file_last_commit_at file_total_commits commit_history_status "
                          "feature_branch repo_stars repo_size_kb repo_language repo_default_branch"), "file_url_sha16")
    kiro = keyed(records("kiro_files", "id repo_name file_path kind feature file_content_sha "
                         "file_content_bytes content_fetch_status"), "id")
    text = inspect_text("specs.jsonl.gz", specs, "spec_tool", "file_url_sha16",
                        ("repo_name", "file_path", "spec_role", "spec_tool"), candidates)
    kiro_text = inspect_text("kiro_specs.jsonl.gz", kiro, "kind", "kiro_file_id",
                             ("repo_name", "file_path", "kind", "feature"))
    repo_list = (ROOT / "sample_repos.txt").read_text().splitlines()
    repos = {r["repo_name"] for r in (*specs.values(), *kiro.values())}
    if repos != set(repo_list) or len(repos) != len(repo_list):
        raise ValueError("Repository list disagrees with the two censuses")
    features = keyed(records("spec_content_features", "file_url_sha16 n_words lang",
                             [("file_url_sha16", "in", sorted(candidates))]), "file_url_sha16")
    prs, leads, links = screen_prs(specs, candidates)
    commits = records("spec_file_commits", "file_url_sha16 repo_name file_path seq_from_oldest commit_sha "
                      "authored_at committed_at message html_url", [("file_url_sha16", "in", sorted(candidates))])
    for commit in commits:
        c = candidates[commit["file_url_sha16"]]
        if any(c[f] != commit[f] for f in ("repo_name", "file_path")):
            raise ValueError(f"Commit belongs to different path: {commit['commit_sha']}")
        commit.update(review_id=c["review_id"], subject=commit["message"].splitlines()[0])
    coverage = []
    for k, c in candidates.items():
        f = features[k]
        words = f["n_words"]
        band = "short" if words <= 300 else "medium" if words <= 800 else "long"
        if (words != c["n_words"] or band != c["length_band"] or f["lang"] != settings["language"]
                or c["spec_role"] not in settings["roles"][c["spec_tool"]]):
            raise ValueError(f"Pilot stratum disagrees for {c['review_id']}")
        matched = [p for p in leads if p["file_url_sha16"] == k]
        typed = [l for l in links if l["spec_url_sha16"] == k]
        n_commits = sum(h["file_url_sha16"] == k for h in commits)
        if n_commits != specs[k]["file_total_commits"]:
            raise ValueError(f"History count disagrees for {c['review_id']}")
        coverage.append({**specs[k], **c, "spec_file_commits": n_commits,
                         "repo_prs_in_release": len({p["pr_number"] for p in prs if p["repo_name"] == c["repo_name"]}),
                         "exact_path_prs": len({p["pr_number"] for p in matched}),
                         "merged_exact_path_code_prs": len({p["pr_number"] for p in matched
                                                            if p["is_merged"] and p["n_code_outside"] > 0}),
                         "typed_pr_targets": len({l["target"] for l in typed if l["rel"] == "pr"}),
                         "typed_issue_targets": len({l["target"] for l in typed if l["rel"] == "issue"})})

    summary = {"manifest_run": fingerprint, "seed": settings["seed"], "candidates": len(ids),
               "candidate_repositories": len({c["repo_name"] for c in coverage}),
               "candidate_tools": dict(Counter(c["spec_tool"] for c in coverage)),
               "candidate_roles": dict(Counter(c["spec_role"] for c in coverage)),
               "candidate_length_bands": dict(Counter(c["length_band"] for c in coverage)),
               "with_local_spec_history": sum(c["spec_file_commits"] > 0 for c in coverage),
               "with_multiple_local_spec_commits": sum(c["spec_file_commits"] > 1 for c in coverage),
               "with_exact_path_pr": sum(c["exact_path_prs"] > 0 for c in coverage),
               "with_merged_code_and_exact_path_pr": sum(c["merged_exact_path_code_prs"] > 0 for c in coverage),
               "with_typed_pr_reference": sum(c["typed_pr_targets"] > 0 for c in coverage),
               "with_pr_layer_for_repo": sum(c["repo_prs_in_release"] > 0 for c in coverage)}
    inventory = {"parquet": parquet_inventory(), "specs.jsonl.gz": text, "kiro_specs.jsonl.gz": kiro_text,
                 "repositories": len(repos), "pr_repositories": len({p["repo_name"] for p in prs}),
                 "distinct_repo_prs": len({(p["repo_name"], p["pr_number"]) for p in prs}),
                 "pr_rows_touching_code": sum(p["touches_code"] == 1 for p in prs),
                 "first_spec_commit_range": [min(r["file_first_commit_at"] for r in specs.values()),
                                             max(r["file_first_commit_at"] for r in specs.values())],
                 "merged_pr_range": [min(p["merged_at"] for p in prs if p["merged_at"]),
                                     max(p["merged_at"] for p in prs if p["merged_at"])],
                 "pilot": summary}
    ratings = read_worksheets(PILOT, ids)
    out.mkdir(parents=True, exist_ok=True)
    write_json(out / "inventory.json", inventory)
    write_json(out / "ratings.json", ratings)
    write_csv(out / "candidate_coverage.csv", sorted(coverage, key=lambda r: r["review_id"]),
              "review_id file_url_sha16 repo_name spec_tool spec_role length_band n_words file_path "
              "file_url text_sha256 content_fetched_at file_first_commit_at file_last_commit_at "
              "spec_file_commits commit_history_status feature_branch repo_default_branch repo_stars "
              "repo_size_kb repo_language repo_prs_in_release exact_path_prs merged_exact_path_code_prs "
              "typed_pr_targets typed_issue_targets".split())
    write_csv(out / "pr_path_evidence.csv", sorted(leads, key=lambda p: (p["review_id"], p["pr_number"], p["tool"])),
              "review_id file_url_sha16 repo_name pr_number tool file_path change_status is_spec title "
              "head_branch base_branch feature_branch_exact is_merged created_at merged_at n_files "
              "n_code_outside files_status pr_url".split())
    write_csv(out / "typed_references.csv", sorted(links, key=lambda l: (l["review_id"], l["rel"], l["target"], l["provenance"])),
              "review_id spec_url_sha16 repo_name rel target provenance same_repo_pr_in_release".split())
    write_csv(out / "spec_commits.csv", sorted(commits, key=lambda c: (c["review_id"], c["seq_from_oldest"])),
              "review_id file_url_sha16 repo_name file_path seq_from_oldest commit_sha authored_at "
              "committed_at subject html_url".split())
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=RESULTS)
    main(parser.parse_args().out)
