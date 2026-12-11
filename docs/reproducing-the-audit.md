# Reproduce the December 7 audit

Start in the project root. The original data and pilot are tracked in commit 2dc0358. Keep the new study scripts and annotations with that input version. The audit was run with Python 3.11.5, PyArrow 23.0.1, Matplotlib 3.10.5 and Git 2.48.1. PyArrow 19 on this machine could read the Parquet footers but failed when reading rows. The files report a PyArrow 23.0.1 writer.

## Local audit and figure

~~~sh
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements-study.txt
.venv/bin/python scripts/audit_pilot.py
.venv/bin/python scripts/plot_pilot_coverage.py
~~~

The first script reads the saved manifest and original reading copies. It streams both JSONL archives, checks IDs, metadata, SHA-256 and text sizes, records the physical schemas, and reconciles both worksheet formats. It fails on conflicting ratings or manifest/source mismatches. Its PR join uses the exact repository and path, then the release's tool/repository/PR key. Counts of distinct PRs collapse tool-table duplicates. Author time, committer time, merge time and content-fetch time have separate columns. The second script plots counts from the generated inventory.

For an independent replay of the sampler, run the existing notebook's data-loading cell and section 7 in a Jupyter environment with pandas and PyArrow 23.0.1. With the saved settings, the selection cell yields 17,013 readable eligible rows and then the 20 IDs in the original manifest order. The audit itself reads that manifest directly. [Original notebook](../example.ipynb)

## Historical case checks

The committed case register and screen can be inspected offline. To recheck the historical joins, fetch the pinned public Git objects into a fresh temporary directory. A bare repository holds data only. The verifier reads trees and commit objects without building either upstream project.

~~~sh
research_cache=$(mktemp -d)
git init --bare "$research_cache/badman.git"
git -C "$research_cache/badman.git" fetch --no-tags --shallow-since=2026-06-01T00:00:00Z https://github.com/Badminton-Apps/badman.git e2ea58d3c6b69010a09b9395cb93f9dbfe3240c1
git init --bare "$research_cache/dreamboard.git"
git -C "$research_cache/dreamboard.git" fetch --no-tags --depth=8 https://github.com/kiaquila/dreamboard.git a0f99810a4d67da4e6cc09d38c938fd0f83ae480 refs/pull/19/head:refs/research/pr19
.venv/bin/python scripts/verify_history.py --badman "$research_cache/badman.git" --dreamboard "$research_cache/dreamboard.git"
.venv/bin/python scripts/s05_window.py --badman "$research_cache/badman.git" --public-records results/pilot_audit/s05_public_records.json --out "$research_cache/recomputed"
~~~

The verifier checks both cases against the original manifest and SpecMine PR file lists. It checks parentage, changesets, merge or squash-tree identity, snapshot Git blobs and timestamps. For S05 it enumerates the non-merge descendants between the two pinned commits, compares each commit to its parent, checks old and new mailing paths and joins the reviewed events to their coded reasons. A missing decision for a matching commit causes an error. The bounded event counts and the missing primary outcome are separate fields.

To independently inspect a classification, open the change URL and any additional evidence in the event table. Compare the actual change with the requirement text at the baseline. Class assignments are judgments subject to team review. Preserve the research assistant's original register and record any adjudicated changes separately.

## Reproduce the 30-day case outcome

The last command above uses the frozen public-record observations and Git objects. It rebuilds the case result and the repository-wide change ledger. Its start is the PR merge, exclusive. Its end is 30 days later, inclusive. The two PR searches independently enumerate public merges using the exact UTC bounds. The saved snapshot also lists public issue/PR conversations and inline comments created in the interval. Submitted review summaries were retrieved for the 11 PRs identified in the annotation file. The snapshot preserves URLs, dates, signals and text hashes and omits author names and comment bodies.

The Git screen walks every commit in the upper revision absent from the merge's ancestry. Side-branch commits are retained even when authored earlier. For ordinary commits it examines changed text lines and exact renames, and for merges it examines combined diffs for paths changed relative to all parents. It checks commit messages, exact implementation/config paths and the identifier list in the script. The evidence table records which files and terms triggered inspection. Commits with no candidate signal, earlier work and repeat delivery have distinct dispositions. An A or C judgment needs an event ID to avoid counting the same event twice across a PR and its commits.

To refresh the public observations, use the following command with a new cache. It reads public GitHub endpoints without credentials. A failed or incomplete query stops processing before a refreshed outcome is written. The saved December 7 observations provide the reproducible input when current issue descriptions, update times or search results change.

~~~sh
.venv/bin/python scripts/s05_window.py --badman "$research_cache/badman.git" --api-cache "$research_cache/api" --fetch --out "$research_cache/refreshed"
~~~

## Output index

### Recheck the December 10 S02 handoff

From the project root, use a temporary bare repository. The three pinned revisions identify the feature PR head, its integration into main and the cutoff tip. The first comparison checks the original baseline against the local scored copy byte for byte.

~~~sh
s02_cache=$(mktemp -d)
git init --bare "$s02_cache/case.git"
s02_git="$s02_cache/case.git"
s02_base=a13e95724be38fa755bec57053f2d2f7763ecd20
s02_impl=58676abee55f6b570fb6a1822216b0e0cb49b061
s02_head=5a03b643cab43b6c4034617952f58e0422416413
s02_merge=0dde06c18131725a2a569e83936fc549a641a9ba
s02_tip=bbf39fb043b47c74c3f81bb6ebd03a1420bb7cf3
git -C "$s02_git" fetch --no-tags --filter=blob:none --shallow-since=2026-04-21T00:00:00Z https://github.com/zhukunpenglinyutong/desktop-cc-gui.git "$s02_head" "$s02_merge" "$s02_tip"
git -C "$s02_git" show "$s02_base:openspec/changes/fix-claude-windows-streaming-visibility-stall/specs/conversation-stream-latency-diagnostics/spec.md" > "$s02_cache/baseline.md"
cmp "$s02_cache/baseline.md" output/rubric_pilot/1a843dcb5c37/S02.md
git -C "$s02_git" merge-base --is-ancestor "$s02_base" "$s02_impl"
git -C "$s02_git" merge-base --is-ancestor "$s02_impl" "$s02_head"
git -C "$s02_git" merge-base --is-ancestor "$s02_merge" "$s02_tip"
git -C "$s02_git" rev-list --count "$s02_merge..$s02_tip"
git -C "$s02_git" log --reverse --full-history --no-merges --no-renames --format='%H %cI %s' "$s02_merge..$s02_tip" -- src/features/threads/utils/streamLatencyDiagnostics.ts src/features/threads/utils/streamLatencyDiagnostics.test.ts
~~~

The range count is 987. The final command reproduces the eight review entries in Git traversal order. The baseline register records the branch choice and Ayman’s signed screen totals. [Baseline register](../results/pilot_audit/s02_baseline_check.json) · [Review queue](../results/pilot_audit/s02_path_review_queue.csv)

### Rebuild the historical comparison

Run `.venv/bin/python scripts/compare_pilot_reviews.py` from the project root. The script joins the frozen profiles to the pre-code text hashes, checks the eight S02 queue classifications against the signed commit sheet, and groups the A and C rows by event ID. In S02, E1 occurs on two commits and contributes one ambiguous event. S17’s empty dates and counts denote its full-scope exclusion. The CSV retains both the five dimension scores and each total. [Historical case table](../results/pilot_reviews/historical_case_results.csv) · [S02 review](../annotations/s02_followup_review_ayman.csv) · [S17 verification instructions](s17-case-findings.md)

### December 7 audit files

| Artifact | Unit and interpretation |
|---|---|
| [Inventory](../results/pilot_audit/inventory.json) | One physical schema, row count and file hash per Parquet table. Contains JSONL checks, capture ranges and pilot coverage counts. |
| [Candidate coverage](../results/pilot_audit/candidate_coverage.csv) | One row per original S ID with provenance, local history availability, text hash, scope proxies and evidence counts. A zero in a PR column means the release returned no such match. |
| [Rubric worksheet inventory](../results/pilot_audit/ratings.json) | Existing scores and evidence by reviewer, file format and rubric version. Reasons are transcribed verbatim. Reviewer A, Reviewer B and consensus remain separate. |
| [File commits](../results/pilot_audit/spec_commits.csv) · [PR matches](../results/pilot_audit/pr_path_evidence.csv) · [Typed references](../results/pilot_audit/typed_references.csv) | Source rows for each local lead. A blank PR lookup on a non-PR reference means the lookup does not apply. |
| [Implementation register](../annotations/implementation_reviews.json) · [Case verification](../results/pilot_audit/verified_history.json) | Two case decisions, source URLs, SHA checks, historical timing and eligibility reasons. A null primary count means missing. |
| [Coded follow-ups](../annotations/s05_followup_review.csv) · [Git history screen](../results/pilot_audit/s05_history_screen.csv) | Nine evidence-based judgments, with their IDs, timestamps and reasons joined to a ledger of 74 non-merge descendants. A blank event classification marks a commit outside the stated screen. |
| [30-day outcome](../results/pilot_audit/s05_30day_result.json) · [Change ledger](../results/pilot_audit/s05_window_changes.csv) · [Public observations](../results/pilot_audit/s05_public_records.json) · [Review decisions](../annotations/s05_window_decisions.json) | One provisional S05 outcome, the 180-commit repository screen, public PR/comment evidence and case-specific judgments. The team has yet to select a common exposure across cases. |
| [Coverage figure](../figures/pilot_history_coverage.png) | Overlapping availability measures for 20 candidates in the local release. |

Use the scripts' --out options to write a second copy for comparison. The audit and Git verifier accept a directory. The plotter accepts an image path and an --inventory input. They write only the named derived files. Team worksheets, raw archives and input annotations are read-only inputs to these commands.
