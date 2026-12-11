# Specification quality and downstream corrections in SpecMine

CS 520 final project · Victor Serra, Rayan Oukani and Ayman Blanco · December 10, 2026

We asked whether higher-quality specifications are associated with fewer specification-related follow-up fixes (RQ1), and which specification characteristics are associated with better downstream outcomes (RQ2). We graded 20 specifications across 18 repositories. Two cases had a verified pre-code text, a frozen score and a completed 30-day public follow-up screen. Both screens found zero confirmed specification-related corrections. The lower-scoring case had three events with unresolved attribution. A third case illustrates why a shipped feature can still lack a valid start date for the scored scope. These observations leave both associations undetermined. [Case data](../results/pilot_reviews/historical_case_results.csv)

## Study design and grading

Victor (Reviewer A) and Ayman (Reviewer B) each submitted all five rubric scores and a justification for all 20 original specifications under v0.1. The two submissions matched on **93 of 100 dimension scores**. All seven differences were one point and occurred across six specifications. Fourteen specifications had matching five-score profiles. On December 8, Rayan reviewed the AI-assisted recommendations and accepted all seven disputed scores as reflecting his own judgment. Rayan then approved all 93 verified transcriptions and froze the existing rubric as v1.0. All 20 reconciled profiles carry forward from v0.1. [Reconciliation record](../annotations/pilot_reconciliation_v0.1.md) · [Approved pilot scores](../annotations/pilot_consensus_v1.0.csv) · [Frozen rubric](../rubric/rubric_v1.0.md)

## Dataset and score distribution

The July SpecMine v1.1 release contains 28,583 specification texts across 415 repositories in its broad census. The team recovered the original 20 pilot texts from 18 repositories. Ten use Spec Kit and ten use OpenSpec. Eight are at most 300 words, six are 301–800 words, and six exceed 800 words. Replaying the sampler with seed 520 recovered the same 20 identifiers in order. This pilot was selected for rubric calibration across tools and lengths. Its score frequencies describe these 20 texts. [Dataset audit](progress-audit.md) · [Sampling settings and text hashes](../output/rubric_pilot/1a843dcb5c37/manifest.json)

| Rubric dimension | Exact matches / numeric pairs | Agreement | Cases for reconciliation |
|---|---:|---:|---|
| Requirements and scope | 18 / 20 | 90% | S15, S17 |
| Testable acceptance criteria | 19 / 20 | 95% | S05 |
| Clarity and lack of redundancy | 18 / 20 | 90% | S05, S11 |
| Relevant references and constraints | 19 / 20 | 95% | S01 |
| Verification guidance | 19 / 20 | 95% | S08 |

The unit for each row is one specification. The overall 93% summarizes repeated judgments within 20 specimens from 18 repositories. Reviewer A's median total was 7.5/10, and B's was 8/10. Six specifications received 10/10 from A and eight from B. The figure shows both submissions and makes visible the concentration at the top of the scale. [Original totals and labels by spec](../results/pilot_reviews/submitted_totals.csv) · [Dimension scores and evidence](../results/pilot_reviews/paired_dimensions.csv)

![Two panels showing the A and B total-score distributions and counts of 0, 1 and 2 for each dimension](../figures/pilot_reviewer_scores.png)

*Both panels use the same 20 purposively sampled specifications. A total requires five numeric scores with reasons. Each reviewer supplied 20 such totals. The dimension panel gives counts for each ordinal score before consensus.* [Figure and comparison code](../scripts/compare_pilot_reviews.py)

The frozen totals ranged from 2 to 10, with a median of 7.5/10. Both reviewers used the same overall label on every case (10 good, nine mixed, one bad). Rayan approved the following examples on December 10 for illustrating the rubric. [Frozen scores](../annotations/pilot_consensus_v1.0.csv)

| Calibration examples | Specification IDs | Selection |
|---|---|---|
| Higher | S03, S04, S06, S07, S14 | All scored 10. Among six tied cases, include both short and both medium specifications. Among the two long cases, S06 preceded S12 in the original sample order. |
| Lower | S01, S02, S09, S10, S19 | S01 scored 2 and was labeled bad. The other four scored 5 and were labeled mixed. Three are short and two are medium. |

S01 and S14 illustrate the distinction within short documentation tasks. S01 promises an order for traversing Jira entities and lists API calls, but leaves the traversal sequence open. S14 gives the precedence order for locating agent definitions in a project and an observable check for what readers can find in the reference. The long higher-scoring example has no length-matched case among the lower five. The groupings illustrate how the rubric was applied. Outcome comparisons use only cases with verified historical evidence. [S01 text](../output/rubric_pilot/1a843dcb5c37/S01.md) · [S14 text](../output/rubric_pilot/1a843dcb5c37/S14.md)

## Methods record

The input checkout is 397b06c. Victor's Markdown and JSON arrived in 0a1f2ff and 29a31cf, followed by Ayman's in 397b06c. Both formats give identical dimension scores and justifications within each reviewer after interpreting digit strings as numeric scores. The audit counted each submission once and checked the saved text against its manifest digest. All 40 narrative totals agree with the sums of their five dimension scores. Three S01 justifications in A's worksheet lack explicit line citations.

In their December 9–10 disclosures, Victor described using AI to summarize structure and scope and explain terms. He reported no access to B’s scores or outcomes. His original S05 worksheet specifically records a downstream discussion before scoring, so S05 blinding is unverified. Ayman described AI assistance with grading and terminology. His account leaves the timing of scoring and access to A’s scores or outcomes unspecified. Seven paired justifications have identical wording across six specifications. Report the 93% as exact agreement between submitted worksheets. [Reviewer accounts](../annotations/pilot_reconciliation_v0.1.md) · [Victor’s original S05 note](../output/rubric_pilot/1a843dcb5c37/reviewer_A.md#L102)

The transcription check covered all 100 cells in the reconciled sheet, including the 93 original agreements. Three of Victor's S01 explanations lacked line numbers. The reconciliation record supplies the relevant passages and attributes the additions to Codex. This check establishes that the sheet carries the submitted and adjudicated values accurately. It cannot establish reviewer independence. [Reconciliation and evidence](../annotations/pilot_reconciliation_v0.1.md)

## Historical outcomes

For each historical case we checked the specification text against the frozen reading copy, traced recorded implementation to its integration branch, and assessed whether that delivery covered the scored scope. The outcome unit is a distinct publicly integrated correction with evidence tying it to an omission, ambiguity or misunderstanding in the original specification. A denotes a confirmed correction, B unrelated development, and C an observed change with uncertain attribution. A case without a qualifying delivery or observable window has a missing outcome. Each window below starts immediately after integration and includes its endpoint. [Study protocol and evidence sources](progress-audit.md) · [Reproducible case table](../results/pilot_reviews/historical_case_results.csv)

| Case and task | Frozen score | Reviewed interval (UTC, 2026) | Confirmed A | Ambiguous events C | Interpretation |
|---|---:|---|---:|---:|---|
| S02 · Windows stream-stall diagnostics | 5/10 | Apr 24 11:56:26 – May 24 11:56:26, main | 0 | 3 | Targeted screen. Attribution and completeness remain uncertain. |
| S05 · Mail transport selection | 8/10 | Jun 9 16:45:49 – Jul 9 16:45:49, develop | 0 | 0 | Broader public integration screen. Prior outcome exposure limits the quality score to descriptive use. |
| S17 · Usage dashboard | 7/10 | No eligible full-scope window | — | — | The dashboard shipped, but the scored windowing and filtering behavior lacked a verified full delivery. |

**S02.** PR 408 delivered diagnostic code and tests to a version branch. PR 418 integrated the same tree into main. Ayman reviewed the eight commits touching the diagnostic source and tests, screened specification changes and searched paths and subjects across the 987-commit range. His signed, AI-assisted register includes ten coded commits: six B and four C. Two C commits concern the same extension from Claude to other engines. The other events concern a backend fix for the same visible symptom and a change to when tool output should suppress an upstream-pending warning. The evidence leaves attribution to the baseline text unresolved in each case. The screen did not exhaustively cover the Rust backend or public issue and PR discussions. [Baseline](../results/pilot_audit/s02_baseline_check.json) · [Signed review](../annotations/s02_followup_ayman_notes.md) · [Commit decisions](../annotations/s02_followup_review_ayman.csv)

**S05.** Victor verified that the pre-code specification matches the scored copy. The public screen covered 180 newly reachable commits and identified 69 PRs merged during the interval. Ayman corroborated the nine mailing-path classifications, all B. For example, a later change touched the mailing service to implement separately specified encounter notifications. Shared paths alone would have misattributed that work. The existing outcome review and Codex’s prior exposure during score adjudication are recorded. [Baseline](../results/pilot_audit/s05_baseline_check.json) · [30-day screen](../results/pilot_audit/s05_30day_result.json) · [Ayman’s nine decisions](../annotations/s05_followup_review_ayman.csv)

**S17.** Victor traced five integrations from byte capture in PR 553 to the dashboard UI in PR 571. At the UI milestone, selecting a time window still returned cumulative statistics for qualifying tools, and the timeline did not apply the required event filters. Follow-up source checks did not establish a later full-scope integration. The team excluded S17 and left both counts missing. S07, S11 and S15 also lacked a verified pre-code text in Victor’s initial checks. [S17 findings and source evidence](s17-case-findings.md) · [Earlier case checks](../results/pilot_audit/s05_baseline_check.json)

## Research questions and limitations

**RQ1.** The two screened specifications differ in score, but their confirmed correction counts are both zero. Spearman’s correlation is undefined because the observed outcome has no variation. As a sensitivity check, classifying only S02’s backend event as A gives one observed correction for S02 versus zero for S05. Counting all three ambiguous events gives three versus zero. These are alternative interpretations of the reviewed events. They do not bound how many corrections the screen might have missed. An association between quality and fewer corrections remains undetermined.

**RQ2.** In rubric order (scope, acceptance criteria, clarity, references, verification), S02 scored 1/1/1/1/1 and S05 scored 2/1/1/2/2. Scope, references and verification therefore move together in the only observed contrast. Acceptance criteria and clarity have identical scores across that contrast. These data cannot identify a characteristic associated with fewer corrections. Across all 20 pilot texts, eight earned full credit for acceptance criteria and twelve for clarity. Those frequencies describe the sample’s writing, independent of follow-up outcomes. [All dimension scores](../annotations/pilot_consensus_v1.0.csv)

The 20 specifications were selected for calibration, and only two supported a follow-up screen. They represent different tasks, repositories and integration branches. Both windows span 30 days, but their searches cover different evidence. Private discussions and unrecorded developer intent also limit attribution. AI assistance, unresolved reviewer blinding and S05’s documented exposure limit interpretation of scoring agreement. A larger study would need comparable public-history coverage and quality scores locked before outcome review across more repositories.

## Reproduction

From the project root, use the environment in the December 7 reproduction guide. The first command refreshes the worksheet inventory. The second reads the submissions, checks text identity and rebuilds the paired ratings, historical case table, S05 record and figure. The original forms, approved v1.0 sheet and historical outcome are inputs. [Environment setup](reproducing-the-audit.md)

~~~sh
.venv/bin/python scripts/audit_pilot.py
.venv/bin/python scripts/compare_pilot_reviews.py
~~~

To recreate the initial score-sheet draft, append `--initialize-draft /path/to/new.csv` to the second command. It copies the 93 exact matches and leaves disputed scores and sign-offs empty. An existing draft is protected against overwrite. The older optional notebook summary expects JSON integers. The comparison script accepts both JSON integers and the digit strings in B's submitted form.
