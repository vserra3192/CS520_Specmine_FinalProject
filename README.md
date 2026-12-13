# CS 520 replication package: specification quality and downstream corrections

This repository contains the team's SpecMine study, the two submission PDFs and the exact pilot inputs. The study scored 20 specifications, screened three 30-day public histories, and documented why S17 lacked a full-scope observation window. All three screens found zero confirmed corrections. S12 was reviewed by Codex and awaits human adjudication. A sensitivity analysis shows how the counts change if ambiguous events are attributed to the specification.

[Research paper (PDF)](output/pdf/CS520-SpecMine-Report.pdf) · [TA slides (PDF)](output/pdf/CS520-SpecMine-Slides.pdf) · [Detailed evidence and decision trail](docs/pilot-review-results.md)

### Install and run

Clone this repository. The clone contains the SpecMine sample archives, Parquet files, frozen specification texts, both original worksheets and the signed outcome registers. Use Python 3.11 and Git. The following commands run from the repository root and rebuild the analysis offline after dependency installation.

```sh
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements-study.txt
.venv/bin/python scripts/audit_pilot.py
.venv/bin/python scripts/compare_pilot_reviews.py
```

| Exhibit or result | Reproduction |
|---|---|
| Selection and sample sizes | The first command after installation verifies the 20 saved texts against the release and writes [inventory.json](results/pilot_audit/inventory.json). To replay selection from the full sample, use the data-loading cell followed by the sampling cell in section 7 of [the notebook](example.ipynb). For this optional replay, add pandas and Jupyter to the analysis environment. The [audit guide](docs/reproducing-the-audit.md) describes the saved settings. |
| Table 1, pilot median and score profiles | The comparison script reads the original submissions, validates the frozen identifiers, text hashes and totals, and writes [paper_statistics.json](results/pilot_reviews/paper_statistics.json) and [paired_dimensions.csv](results/pilot_reviews/paired_dimensions.csv). Divide original matches by the 20 specs to reproduce each agreement percentage. The human-approved scores and exemplars are archived inputs. |
| Figure 1 | The comparison script rebuilds [the two-panel PNG](figures/pilot_reviewer_scores.png) from the original reviewer totals and dimension scores. |
| Table 2 and RQ2 | The same script joins each frozen profile to its verified baseline and writes [historical_case_results.csv](results/pilot_reviews/historical_case_results.csv). Empty S17 counts and dates denote exclusion. [S17 scope check](docs/s17-case-findings.md) |
| RQ1 sensitivity analysis (slide 5) | Read the `corrections` arrays in [paper_statistics.json](results/pilot_reviews/paper_statistics.json) in S02, S05, S12 order. The confirmed counts in `rq1_observed` are (0, 0, 0). For the backend-stall scenario, add the single S02 event E2 identified in [the review](annotations/s02_followup_ayman_notes.md) to get (1, 0, 0). The `sensitivity_all_reviewed_ambiguous_counted` counts are (3, 0, 0). The JSON also preserves the planned Spearman check, which is undefined for the confirmed counts. |
| Manual classifications and upstream history | Start with the [pinned-history reproduction guide](docs/reproducing-the-audit.md). It includes the S02 and S05 Git windows. The [S12 review and replay](docs/s12-followup-review.md) documents the third window, coverage, decisions and reviewer provenance. Running these upstream checks requires network access or cached Git objects. |

To regenerate without changing the saved comparison, pass `--out` to each audit script and `--figure` to the comparison script. The latter writes the figure at the path you supply. The data audit and comparison scripts use read-only source annotations. Source details for the upstream SpecMine distribution follow below.

### Presentation and paper sources

Open the [paper source](docs/final-report.html) and [presentation source](docs/ta-presentation.html) locally in a browser. The slides source includes a timed rehearsal cue after each slide (6 minutes 35 seconds total). The PDF print styles omit the cues. To re-export, use Chrome's Save as PDF, scale 100%, CSS page size, background graphics on, and browser headers/footers off. The paper uses Letter paper, 11-point main text, and one-inch margins.

---

## SpecMine v1.1 — 500-repository sample

SpecMine is a large-scale corpus of **Spec-Driven Development (SDD)** artifacts
mined from public GitHub repositories: the Markdown specifications that AI coding
agents turn into code, attributed to the tool that produced them, enriched with
full repository metadata and commit history, and, for a subsample of
repositories, followed into the pull requests that change them.

This repository is the **curated 500-repository sample** for the MSR 2027 Mining
Challenge. It is a faithful slice of every layer of the full dataset, small enough
to clone and query in minutes. The full v1.0 dataset (MySQL dump plus CSV/Parquet
exports and the complete spec-contents JSONL) is published on Zenodo, with a
per-table Parquet mirror on Hugging Face:

- **Full dataset (Zenodo, citable DOI):** <https://doi.org/10.5281/zenodo.22102779>
- **Parquet mirror (Hugging Face):** <https://huggingface.co/datasets/ShyAgarwal/specmine>
- **Snapshot:** SpecMine v1.1, July 2026 snapshot (Kiro census fully enriched in v1.1:
  content, repository objects, commit histories capped at the broad census's
  2026-07-11 crawl end, and the 39 features — this sample carries the enriched
  Kiro tables for its 100 Kiro repositories).

## What SpecMine captures (full dataset)

| Layer | Count | This sample |
|---|---:|---|
| Broad census (`spec.md`/`specs.md`, 17 named tools) | 470,795 specs / 73,030 repos | 28,583 specs / 415 repos |
| Kiro census (`.kiro/specs` requirements/design/tasks) | 98,574 artifacts / 12,910 repos | 18,585 / 100 repos |
| PR layer (spec-touching PRs, ≥10-star repos) | 5,992 PRs / 581 repos | 5,335 PRs / 229 repos |
| OpenSpec change artifacts | 266,230 | 22,992 |
| Traceability index (typed references) | 2,421,323 | 261,032 |

The PR sweep targeted 11 tools, but `specweave` yielded no spec-touching PRs, so
**10 tools** actually appear in `pull_requests` (both in the full dataset and this
sample).

The 500 sample repositories were selected to cover every one of the 17 named
tools and 4 path buckets, the Kiro census, and the PR layer. Selection is
reproducible (see `sample_repos.txt` for the exact list): the PR-richest 229
repositories, at least three repositories per named tool, and the highest-starred
broad-census repositories to bring the broad-census set to 400, plus 100 Kiro
repositories. Because 15 of those Kiro repositories also carry a `spec.md`, the
final counts are 415 distinct broad-census repositories and 85 Kiro-only, for 500
in total.

**The sample is deliberately not representative of the full corpus.** Because it
is star-curated, 61% of its broad-census repositories have ≥100 stars and 82% are
licensed, against 1.3% and 39% in the full corpus; its specs also skew more recent
(97.5% first committed in 2026 vs 92%). Use the sample to learn the schema and
prototype queries, not to estimate population rates.

## Layout

```
data/                         Parquet, one file per released table (zstd)
  spec_files.parquet          broad-census spine (repo object, provenance, attribution)
  spec_file_commits.parquet   per-file commit history
  spec_content_features.parquet   39 structural / requirement-template features per spec
  spec_links.parquet          traceability index (typed references)
  kiro_files.parquet          Kiro requirements / design / tasks (+ content hashes, commit counts)
  kiro_repos.parquet          v1.1: repository objects for the sample's Kiro repos
  kiro_file_commits.parquet   v1.1: per-artifact Kiro commit histories
  kiro_content_features.parquet   v1.1: 39 features over Kiro artifact content
  openspec_artifact_files.parquet   OpenSpec proposals / designs / task lists (+ content)
  openspec_code_refs.parquet  OpenSpec task-to-code refs resolved on the git tree
  pull_requests.parquet       PR layer: the 11 <tool>_prs tables unioned (10 non-empty), with a `tool` column
  pr_files.parquet            PR layer: per-file changesets, each file flagged spec/code
  repo_trees.parquet          git-tree metadata references resolve against
specs.jsonl.gz                raw Markdown of every sample broad-census spec
kiro_specs.jsonl.gz           v1.1: raw Markdown of the sample's Kiro artifacts
schema.sql                    CREATE TABLE for each shipped table (MySQL types)
DATA_DICTIONARY.md            every shipped column, typed and described
sample_repos.txt              the 500 repo_name values in this sample
load.py                       load the Parquet with pandas and run the flagship query
example.ipynb                 worked examples over the sample
```

Every identifier (`repo_name`, `file_url`, `pr_number`) is a live GitHub value,
so any row can be re-fetched or joined to external sources.

## Quick start

```bash
pip install pandas pyarrow            # duckdb optional
python load.py                        # loads every table, prints a summary + the co-change query
```

Pandas:

```python
import pandas as pd
prs = pd.read_parquet("data/pull_requests.parquet")
prf = pd.read_parquet("data/pr_files.parquet")

# "which specs change in the same PR as code?" — the flagship spec->code query
cochange = prs[prs.touches_code == 1]
files = prf.merge(cochange[["tool", "repo_name", "pr_number"]],
                  on=["tool", "repo_name", "pr_number"])
print(files[files.is_spec == 1].shape, "spec files changed alongside code")
```

DuckDB (query the Parquet directly, no load step):

```sql
SELECT tool, COUNT(*) AS cochange_prs
FROM 'data/pull_requests.parquet'
WHERE touches_code = 1
GROUP BY tool ORDER BY cochange_prs DESC;
```

Spec text (`specs.jsonl.gz`) joins to `spec_files` on `file_url_sha16`:

```python
import gzip, json
with gzip.open("specs.jsonl.gz", "rt") as f:
    specs = [json.loads(l) for l in f]      # {file_url_sha16, repo_name, file_path, spec_tool, spec_role, content}
```

MySQL: create the tables with `schema.sql`, then load each Parquet (for example
with `pandas.DataFrame.to_sql`, or convert to CSV and `LOAD DATA`).

## How the sample maps to the full release

- **PR layer.** The full MySQL release stores the PR layer as 11 per-tool table
  pairs (`openspec_prs`/`openspec_pr_files`, `speckit_prs`/`speckit_pr_files`, and
  so on). This sample unions them into `pull_requests.parquet` and
  `pr_files.parquet` and adds a `tool` column, which is easier to query and
  loses nothing.
- **What "spec-touching" means, and orphan PRs.** A PR enters the sweep when a
  commit that modified a spec file is associated with it (GitHub's
  `/commits/{sha}/pulls`); the changeset then comes from the PR's net diff
  (`/pulls/{num}/files`). These two GitHub views can disagree, so a few PRs carry
  `n_spec_files = 0`: 5 of 5,992 (0.08%) in the full dataset, 3 because the diff is
  truncated at GitHub's 3,000-file-per-PR cap and 2 because the spec commit sits in
  shared or ancestor history that the net diff no longer shows. Filter on
  `n_spec_files > 0` if you need every PR to contain a visible spec file.
- **Kept set.** Both the sample and the full release ship only kept specs
  (`not_spec_filter = 0`). The not-a-spec filter (package caches, vendored trees,
  pre-2024 files) is a documented, reversible rule, so any excluded file can be
  recovered by re-running the pipeline or re-fetching it from GitHub.
- **Dropped columns.** Commit-email addresses, GPG-signature blobs, and avatar
  URLs are dropped at release time; raw `file_content` moves to `specs.jsonl.gz`.
  Author and committer logins and numeric IDs are kept (they are public and are
  what makes authorship analysis possible).

## Licensing, ethics, and privacy

All artifacts come from public GitHub repositories, collected within the API
terms of service. Every repository row keeps its SPDX license so you can filter
to license-compatible subsets; redistribution follows each repository's own
terms. Public handles are kept; private contact details are not. Please avoid
deanonymization and keep personal data out of published results beyond aggregate
analysis.

## Citation

Cite the SpecMine dataset (Zenodo, latest version):

```bibtex
@dataset{specmine_v1_2026,
  author    = {Agarwal, Shyam and Vasilescu, Bogdan},
  title     = {SpecMine: A Large-Scale Corpus of Spec-Driven Development Artifacts},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.22102779},
  url       = {https://doi.org/10.5281/zenodo.22102779}
}
```

The accompanying MSR 2027 Mining Challenge paper will be linked here once the
preprint is posted.
