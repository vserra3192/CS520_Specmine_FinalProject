"""Reproduce S05's provisional 30-day public-history outcome."""

import argparse
import csv
import hashlib
import json
import re
import subprocess
from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from audit_pilot import RESULTS, ROOT, write_csv, write_json
from verify_history import blob, git, utc


REPO = "Badminton-Apps/badman"
API = "https://api.github.com"
REPO_API = f"{API}/repos/{REPO}"
LATER_TIP = "9edd7314ba42585ca3d34d958e0f58c0c16cdbb0"
TERMS = re.compile(r"035-multi-provider-mail|#1001\b|multi.provider.mail|resend\b|nodemailer|\bsmtp\b|"
                   r"SmtpProvider|MailTransport|MailSendOptions|MailingService|sendTestMail|"
                   r"MAIL_(?:PROVIDER|TRANSPORT_TOKEN|ENABLED|HOST|USER|PASS|SUBJECT_PREFIX)\b|"
                   r"RESEND_API_KEY|DEV_EMAIL_DESTINATION", re.I)


class PublicRecords:
    def __init__(self, cache, fetch, repository=REPO):
        self.repository = repository
        self.cache, self.fetch = cache, fetch
        self.queries = {}

    def read(self, name, url):
        path = self.cache / f"{name}.json"
        if not path.exists():
            if not self.fetch:
                raise ValueError(f"Missing {path}. Use --fetch to retrieve public records.")
            self.cache.mkdir(parents=True, exist_ok=True)
            request = Request(url, headers={"User-Agent": "CS520-SpecMine-study", "Accept": "application/vnd.github+json"})
            with urlopen(request, timeout=45) as response:
                data = response.read()
            json.loads(data)
            path.write_bytes(data)
        self.queries[name] = url
        return json.loads(path.read_bytes())

    def search(self, name, query):
        results = []
        for page in range(1, 11):
            params = {"q": f"repo:{self.repository} {query}", "per_page": 100, "page": page}
            if name == "period-items":
                params.update(sort="created", order="asc")
            cache_key = name if name == "period-merged" and page == 1 else f"{name}-{page}"
            data = self.read(cache_key, f"{API}/search/issues?{urlencode(params)}")
            if data["incomplete_results"] or data["total_count"] > 1000:
                raise ValueError("Incomplete search. Partition the public query before using the result.")
            results.extend(data["items"])
            if len(results) == data["total_count"] == len({item["id"] for item in results}):
                return results
        raise ValueError("Could not reconcile search pages")

    def comments(self, name, location, start, end):
        result = []
        page = 1
        previous = ""
        while True:
            query = urlencode(dict(since=start, sort="created", direction="asc", per_page=100, page=page))
            data = self.read(f"period-{name}-{page}", f"{API}/repos/{self.repository}/{location}/comments?{query}")
            for comment in data:
                created = comment["created_at"]
                if created < previous:
                    raise ValueError("Comment pagination lost chronological ordering")
                previous = created
                if created > end:
                    return result
                if created > start:
                    result.append(comment)
            if len(data) < 100:
                return result
            page += 1


def expand_decisions(groups, key):
    result = {}
    for group in groups:
        if group["class"] not in {"A", "B", "C", "original_delivery", "predates", "outside_window", "no_integration"} or not group["reason"].strip():
            raise ValueError(f"Invalid {key} review judgment")
        for identifier in group[key]:
            if identifier in result:
                raise ValueError(f"Duplicate review decision for {identifier}")
            result[identifier] = {k: v for k, v in group.items() if k != key}
    return result


def signals(text):
    return sorted({m.group().lower() for m in TERMS.finditer(text)})


def patch_signals(repo, sha, parents):
    args = ["git", "-C", str(repo), "-c", "core.quotePath=false", "diff-tree",
            "--no-color", "--no-ext-diff", "--no-textconv", "--no-commit-id", "--unified=0", "-r", "-p"]
    if len(parents) > 1:
        args.extend(["-c", "--no-renames", sha])
    else:
        args.extend(["--find-renames=100%", parents[0], sha])
    patch = subprocess.check_output(args).decode("utf-8", errors="replace")
    hits = {}
    path = ""
    width = len(parents)
    for line in patch.splitlines():
        if line.startswith("diff --git "):
            path = line.split(" b/", 1)[-1]
        elif line.startswith(("diff --combined ", "diff --cc ")):
            path = line.split(" ", 2)[2]
        elif len(line) >= width and not line.startswith(("+++ ", "--- ")):
            prefix = line[:width]
            if set(prefix) <= set(" +-") and ("+" in prefix or "-" in prefix):
                found = signals(line[width:])
                if found:
                    hits.setdefault(path, set()).update(found)
    return {p: sorted(terms) for p, terms in hits.items()}


def inspect_commits(repo, case, decisions):
    interval = f"{case['merge_sha']}..{case['history_tip']}"
    revs = git(repo, "log", "--reverse", "--topo-order", "--format=%H%x09%P%x09%cI%x09%s", interval)
    core = {".env.example", "libs/utils/src/config/configuration.ts", "packages/utils/src/config/configuration.ts"}
    prefixes = tuple(case["screened_prefixes"])
    rows, used = [], set()
    for line in revs.splitlines():
        sha, parents, at, subject = line.split("\t", 3)
        parents = parents.split()
        if not parents:
            raise ValueError("Shallow boundary inside the review range")
        if len(parents) > 1:
            revisions = ["-c", sha]
        else:
            revisions = [parents[0], sha]
        names = git(repo, "diff-tree", "-r", "--no-commit-id", "--name-only", "--no-renames", *revisions).splitlines()
        paths = [p for p in names if p in core or p.startswith(prefixes)]
        hits = patch_signals(repo, sha, parents)
        message_hits = signals(git(repo, "log", "-1", "--format=%B", sha))
        decision = decisions.get(sha[:10], {})
        if (hits or paths or message_hits) and not decision:
            raise ValueError(f"Unreviewed source candidate {sha}")
        if decision:
            used.add(sha[:10])
        rows.append({"commit_sha": sha, "committed_at": utc(at), "parents": " ".join(parents), "subject": subject,
                     "matched_paths": json.dumps(paths), "message_terms": json.dumps(message_hits),
                     "changed_line_terms_by_file": json.dumps(hits, sort_keys=True),
                     "decision": decision.get("class", "no_candidate"), "reason": decision.get("reason", ""),
                     "source": decision.get("source", ""), "commit_url": f"https://github.com/{REPO}/commit/{sha}"})
    if used != decisions.keys():
        raise ValueError(f"Reviewed change missing or ambiguous in pinned range: {decisions.keys() - used}")
    return rows


def public_evidence(client, case, decisions, review_prs, end):
    start = case["merged_at"]
    items = client.search("period-items", f"created:<={end[:10]} updated:>={start[:10]}")
    merged_query = client.search("period-merged", f"is:pr merged:{start[:10]}..{end[:10]}")
    def merged_ids(records):
        return {r["number"] for r in records
                if start < (r.get("pull_request", {}).get("merged_at") or "") <= end}
    merged = merged_ids(merged_query)
    if merged != merged_ids(items):
        raise ValueError("Independent PR queries disagree")
    query = urlencode({"sha": LATER_TIP, "until": end, "per_page": 1})
    tip = client.read("period-end", f"{REPO_API}/commits?{query}")[0]["sha"]
    if tip != case["history_tip"]:
        raise ValueError("Historical cutoff points to a different commit")
    promotion = client.read("promotion-commits", f"{REPO_API}/pulls/1005/commits?per_page=100")
    promotion_shas = [c["sha"] for c in promotion]
    if not {case[k] for k in ("first_revision", "next_revision", "merge_sha")} <= set(promotion_shas):
        raise ValueError("The promotion evidence changed")
    public_items = []
    for item in sorted(items, key=lambda i: i["number"]):
        number = item["number"]
        body = item.get("body") or ""
        found = signals(item["title"] + "\n" + body)
        if found and number not in decisions:
            raise ValueError(f"New public-record candidate #{number} requires review")
        public_items.append({"number": number, "kind": "PR" if "pull_request" in item else "issue",
                             "title": item["title"], "url": item["html_url"], "created_at": item["created_at"],
                             "merged_at": item.get("pull_request", {}).get("merged_at"), "closed_at": item["closed_at"],
                             "updated_at_at_retrieval": item["updated_at"], "merged_in_window": number in merged,
                             "terms": found, "body_sha256_at_retrieval": hashlib.sha256(body.encode()).hexdigest(),
                             "review": decisions.get(number)})
    if set(decisions) - {item["number"] for item in items}:
        raise ValueError("A reviewed PR/issue is missing from search")
    discussions = []
    def add_discussion(row, number, kind, at):
        body = row.get("body") or ""
        terms = signals(body)
        if terms and number not in decisions:
            raise ValueError(f"Unreviewed discussion candidate: {row['html_url']}")
        discussions.append({"kind": kind, "number": number, "url": row["html_url"], "at": at,
                            "terms": terms, "state": row.get("state"), "path": row.get("path"),
                            "author_kind": (row.get("user") or {}).get("type"),
                            "body_sha256_at_retrieval": hashlib.sha256(body.encode()).hexdigest()})
    for name, location in (("comments", "issues"), ("review", "pulls")):
        for row in client.comments(name, location, start, end):
            number = int((row.get("issue_url") or row["pull_request_url"]).split("/")[-1])
            add_discussion(row, number, "conversation_comment" if name == "comments" else "inline_review", row["created_at"])
    for number in review_prs:
        reviews = client.read(f"period-summaries-{number}", f"{REPO_API}/pulls/{number}/reviews?per_page=100")
        if len(reviews) == 100:
            raise ValueError(f"Paginate the reviews of #{number} before using them")
        for row in reviews:
            if start < (row.get("submitted_at") or "") <= end:
                add_discussion(row, number, "submitted_review", row["submitted_at"])
    if len({d["url"] for d in discussions}) != len(discussions):
        raise ValueError("Duplicate public discussion evidence")
    return {"repo_name": REPO, "start_exclusive": start, "end_inclusive": end,
            "items": public_items, "discussions": discussions, "review_summary_prs": review_prs,
            "merged_prs_in_window": len(merged), "promotion_commit_shas": promotion_shas,
            "pinned_later_revision": LATER_TIP, "checked_end_revision": tip, "queries": client.queries}


def main(repo, client, frozen, out):
    cases = json.loads((ROOT / "annotations/implementation_reviews.json").read_bytes())["cases"]
    case = next(c for c in cases if c["review_id"] == "S05")
    review = json.loads((ROOT / "annotations/s05_window_decisions.json").read_bytes())
    decisions = expand_decisions(review["commit_groups"], "commits")
    with (ROOT / "annotations/s05_followup_review.csv").open(newline="", encoding="utf-8") as f:
        for d in csv.DictReader(f):
            key = d["commit_sha"][:10]
            if key in decisions or d["classification"] not in {"A", "B", "C"} or not d["reason"].strip():
                raise ValueError(f"Conflicting or incomplete case review for {key}")
            decision = {"class": d["classification"], "reason": d["reason"], "source": d["additional_evidence"]}
            if d["classification"] in {"A", "C"}:
                if not d.get("event_id"):
                    raise ValueError(f"Add a logical event ID for {key} before counting corrections")
                decision["event_id"] = d["event_id"]
            decisions[key] = decision
    rows = inspect_commits(repo, case, decisions)
    item_decisions = expand_decisions(review["item_groups"], "numbers")
    end = utc((datetime.fromisoformat(case["merged_at"]) + timedelta(days=30)).isoformat())
    if frozen:
        public = json.loads(frozen.read_bytes())
    else:
        public = public_evidence(client, case, item_decisions, review["context_prs_for_review_summaries"], end)
    items = public["items"]
    observed_merged = sum(case["merged_at"] < (i["merged_at"] or "") <= end for i in items)
    if (public["repo_name"] != REPO or public["start_exclusive"] != case["merged_at"]
            or public["end_inclusive"] != end or public["checked_end_revision"] != case["history_tip"]
            or observed_merged != public["merged_prs_in_window"] or len({i["number"] for i in items}) != len(items)):
        raise ValueError("Public evidence disagrees with the case, window, or PR denominator")
    if any(item["review"] != item_decisions.get(item["number"]) for item in items):
        raise ValueError("Stored public-record decisions disagree with annotation version")
    pairs = {}
    for old in (".env.example", "specs/035-multi-provider-mail/spec.md", "libs/utils/src/config/configuration.ts",
                "libs/backend/mailing/src/mailing.module.ts", "libs/backend/mailing/src/providers/resend.provider.ts",
                "libs/backend/mailing/src/providers/smtp.provider.ts", "libs/backend/mailing/src/providers/mail-transport.interface.ts",
                "libs/backend/mailing/src/services/mailing/mailing.service.ts"):
        new = old.replace("libs/backend/mailing/", "packages/backend-mailing/").replace("libs/utils/", "packages/utils/")
        first, last = blob(repo, case["merge_sha"], old), blob(repo, case["history_tip"], new)
        if not first or not last:
            raise ValueError(f"Missing implementation file: {old} or {new}")
        pairs[old] = {"end_path": new, "start_blob": first, "end_blob": last, "equal": first == last}
    dispositions = list(decisions.values()) + list(item_decisions.values())
    by_class = Counter(r["decision"] for r in rows)
    # Both a PR and its commit may describe the same repair. Require a shared event ID to count it.
    event_ids = {k: sorted({d["event_id"] for d in dispositions if d["class"] == k}) for k in ("A", "C")}
    result = {"review_id": "S05", "file_url_sha16": case["file_url_sha16"], "pr_url": case["pr_url"],
              "baseline": case["first_revision"], "rubric_score": None, "start_exclusive": case["merged_at"],
              "end_inclusive": end, "days": 30, "git_changes": len(rows), "commit_screen_counts": dict(by_class),
              "merged_prs": public["merged_prs_in_window"], "discussion_counts": dict(Counter(d["kind"] for d in public["discussions"])),
              "confirmed_public_corrections": len(event_ids["A"]), "ambiguous_public_events": len(event_ids["C"]),
              "events": event_ids, "scope": review["question"], "coded_by": review["source"],
              "implementation_blobs": pairs, "common_study_window_adopted": False}
    out.mkdir(parents=True, exist_ok=True)
    write_csv(out / "s05_window_changes.csv", rows, list(rows[0]))
    if not frozen or frozen.resolve() != (out / "s05_public_records.json").resolve():
        write_json(out / "s05_public_records.json", public)
    write_json(out / "s05_30day_result.json", result)
    print(json.dumps({k: result[k] for k in ("git_changes", "merged_prs", "discussion_counts",
                    "confirmed_public_corrections", "ambiguous_public_events")}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--badman", required=True, type=Path, help="Git repository with full blobs for the interval")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--api-cache", type=Path, help="directory for public GitHub API responses")
    source.add_argument("--public-records", type=Path, help="use the saved public evidence without a live API request")
    parser.add_argument("--fetch", action="store_true", help="download missing responses into the cache")
    parser.add_argument("--out", type=Path, default=RESULTS)
    args = parser.parse_args()
    if args.fetch and args.public_records:
        parser.error("--fetch requires --api-cache")
    main(args.badman, PublicRecords(args.api_cache, args.fetch), args.public_records, args.out)
