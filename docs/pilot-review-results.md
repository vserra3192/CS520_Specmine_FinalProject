# Pilot review results · December 8, 2026

Victor (Reviewer A) and Ayman (Reviewer B) each submitted all five rubric scores and a justification for all 20 original specifications under v0.1. The two submissions matched on **93 of 100 dimension scores**. All seven differences were one point and occurred across six specifications. Fourteen specifications had matching five-score profiles. On December 8, Rayan reviewed the AI-assisted recommendations and accepted all seven disputed scores as reflecting his own judgment. Rayan then approved all 93 verified transcriptions and froze the existing rubric as v1.0. All 20 reconciled profiles carry forward from v0.1. [Reconciliation record](../annotations/pilot_reconciliation_v0.1.md) · [Approved pilot scores](../annotations/pilot_consensus_v1.0.csv) · [Frozen rubric](../rubric/rubric_v1.0.md)

## Agreement and quality distribution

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

The final good/mixed/bad labels matched on every case, with 10 good, nine mixed and one bad (S01). Six cases tie at 10 from both reviewers (S03, S04, S06, S07, S12 and S14). S02, S09, S10 and S19 each scored 5 from both and were labeled mixed. These four and S01 are the bottom five by both submitted totals. If used as *relatively lower-scoring* examples, preserve their mixed labels and document how task scope compares with the higher-scoring examples. The team has yet to select or approve the final contrasts.

## Methods record

**Proposed calibration examples for team review.** Ranking by the reconciled v0.1 total gives S01 (2/10), S02, S09, S10 and S19 (each 5/10) as the five lower examples. Six cases tie at 10/10. To illustrate similar lengths, use both short cases (S07, S14), both medium cases (S03, S04), and one long case (S06, the earlier sampled ID of the two tied long cases). S12 is the equally scoring long alternate. The lower group contains three short and two medium cases. S14 and S01 offer a concrete short-documentation contrast. The long example has no lower-scoring counterpart in the same length band among the bottom five. This selection rule uses score, length band and saved sample order. It supports rubric illustration only. [Manifest](../output/rubric_pilot/1a843dcb5c37/manifest.json) · [Approved pilot scores](../annotations/pilot_consensus_v1.0.csv)

The input checkout is 397b06c. Victor's Markdown and JSON arrived in 0a1f2ff and 29a31cf, followed by Ayman's in 397b06c. Both formats give identical dimension scores and justifications within each reviewer after interpreting digit strings as numeric scores. The audit counted each submission once and checked the saved text against its manifest digest. All 40 narrative totals agree with the sums of their five dimension scores. Three S01 justifications in A's worksheet lack explicit line citations.

Rayan's present understanding is that the reviewers assigned scores and used AI while iterating. The extent of assistance, whether it changed any scores, and whether either reviewer saw the other's work or the outcome audit before locking grades are unconfirmed. The audit was present in the repository before both final submissions. Seven paired justifications have identical wording across six specifications. These facts do not establish how the reviewers worked. Report the result as descriptive agreement between submitted worksheets. Record each reviewer's account before interpreting it as independent human reliability.

The transcription check covered all 100 cells in the reconciled sheet, including the 93 original agreements. Three of Victor's S01 explanations lacked line numbers. The reconciliation record supplies the relevant passages and attributes the additions to Codex. This check establishes that the sheet carries the submitted and adjudicated values accurately. It cannot establish reviewer independence. [Reconciliation and evidence](../annotations/pilot_reconciliation_v0.1.md)

## Historical feasibility case

For S05 the stable file ID, text SHA-256 and Git blob tie both grades to the verified pre-code revision. A submitted 8/10 and B submitted 10/10. The approved v1.0 score is 8/10. Codex had previously analyzed the outcome when it advised on the two disputed cells. The first 30 days of public integrations yielded zero confirmed specification-related corrections and zero unresolved candidate events under the recorded scope. [Reconciliation record](../annotations/pilot_reconciliation_v0.1.md) · [Original ratings joined to the outcome](../results/pilot_reviews/s05_provisional_join.json) · [Window and evidence counts](../results/pilot_audit/s05_30day_result.json)

There is **one case with a frozen score and an observed outcome**. The prior outcome exposure during adjudication limits S05 to descriptive use. Spearman correlation, high/low outcome comparisons and ranking the five dimensions cannot be estimated from one case. The observed zero belongs to S05. All other candidates lack a comparable measured outcome in this analysis.

## Reproduction

From the project root, use the environment in the December 7 reproduction guide. The first command refreshes the worksheet inventory. The second reads the submissions, checks text identity and rebuilds the paired data, provisional case join and figure. The original forms, approved v1.0 sheet and historical outcome are inputs. [Environment setup](reproducing-the-audit.md)

~~~sh
.venv/bin/python scripts/audit_pilot.py
.venv/bin/python scripts/compare_pilot_reviews.py
~~~

To recreate the initial score-sheet draft, append `--initialize-draft /path/to/new.csv` to the second command. It copies the 93 exact matches and leaves disputed scores and sign-offs empty. An existing draft is protected against overwrite. The older optional notebook summary expects JSON integers. The comparison script accepts both JSON integers and the digit strings in B's submitted form.
