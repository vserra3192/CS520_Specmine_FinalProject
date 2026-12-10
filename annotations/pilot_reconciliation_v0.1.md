# Pilot reconciliation worksheet · rubric v0.1

Rayan Oukani adjudicated all seven differences between Victor (A) and Ayman (B) on December 8, 2026. He reviewed the AI-assisted recommendations and stated that all seven reflected his own independent judgment. Codex had previously analyzed the S05 outcome before preparing its two recommendations. [Rubric anchors](../rubric/pilot-review-guide.md) · [All 100 score pairs and both original reasons](../results/pilot_reviews/paired_dimensions.csv) · [Line-numbered packet](../output/rubric_pilot/1a843dcb5c37/reading_packet.md)

| Specification and dimension | A | B | Question considered | Accepted score | Basis and source lines |
|---|---:|---:|---|---|---|
| S01 · References and constraints | 2 | 1 | Lines 16 and 19–41 promise an order of operations and identify APIs and a companion document. Do those references supply enough context to determine that order? If judging a missing prerequisite, identify exactly which one. | **1** | The table identifies the board ID needed to list sprints. The project-to-board selection step remains unspecified (lines 16–41). |
| S05 · Acceptance criteria | 1 | 2 | Lines 20–51 give provider and disabled-mode outcomes. Line 91 says a disabled transport is never called, while line 151 says that mode exercises both provider paths. Can both paths be judged to pass from this observation? | **1** | A saved file cannot demonstrate that either provider sends mail because disabled mode bypasses the transport (lines 42–51, 91, 151). |
| S05 · Clarity | 1 | 2 | Lines 74–76, 100–102 and 168 distinguish per-send behavior from cached SMTP verification. Does any material ambiguity remain in that wording or in line 151? If the same sentence affects two dimensions, explain the separate effects. | **1** | Exercising both paths could mean choosing each configuration or actually invoking each provider. Those readings lead to different tests (lines 42–51, 91, 151). |
| S08 · Verification guidance | 2 | 1 | Lines 9–29 give an invocation, example inputs and assertions for mapping, filtering, an unavailable tool and an empty result. Decide whether validating this adapter also requires fixtures for each individual rule. | **2** | The adapter scenarios specify inputs, calls and expected findings for mapping, filtering, a missing binary and an empty result (lines 5–29). |
| S11 · Clarity | 1 | 2 | Compare the broad intermediate-error wording at lines 43 and 51 with FR-003 at line 104, which limits it to errors before a result set. Do these passages give a reader one interpretation? Also consider the unspecified timeout at line 93. | **1** | The intermediate-error story and success criterion cover a broader case than the pre-result error requirement. What the caller sees after a first result and a later error is unclear (lines 43–52, 102–105, 119). |
| S15 · Requirements and scope | 1 | 2 | Lines 15 and 24 identify the two UI rows that must wrap and prohibit horizontal overflow. Does the missing minimum width leave a material product boundary open, or is the scope already clear enough? | **2** | The affected surfaces, preserved behavior and two rows that must wrap are explicit. The missing width affects acceptance testing (lines 9–15, 19–24). |
| S17 · Requirements and scope | 1 | 2 | Line 43 gives p50/p95 as an example. Lines 105 and 109 require a high percentile and a freshness bound. Consider whether the example, v1 boundaries and exclusions at lines 148–153 settle which behavior belongs in v1. | **2** | V1 defines the latency statistics, freshness requirement and bytes proxy, and defers token estimates. The precise percentile and freshness target affect acceptance testing (lines 43–48, 98–115, 148–153). |

Rayan requested a second reading of the seven differences. For each cell, Codex recorded a proposed score, the controlling passages and its reasoning. [AI-assisted recommendations](pilot_adjudication_notes_v0.1.md)

**Scope of sign-off**

On December 8, 2026, Rayan approved the 93 verified transcriptions and authorized the v1.0 freeze. Together with his seven adjudicated decisions, this completes all 100 scores. The approval date records adoption of the reconciled sheet. Original reviews were conducted under v0.1. The v0.1 draft preserves the earlier disputed-cell decisions. [Approved scores](pilot_consensus_v1.0.csv) · [Frozen rubric](../rubric/rubric_v1.0.md) · [Earlier draft](pilot_consensus_draft_v0.1.csv)

- Disputed-cell adjudicator: Rayan Oukani, December 8, 2026. Victor and Ayman supplied the original ratings.
- On December 8 Codex compared the score sheet with both original submissions. All 93 matching cells transcribed correctly. There were 18 matches for scope, 19 for acceptance criteria, 18 for clarity, 19 for references and 19 for verification. The 20 source hashes matched the manifest. Each reviewer’s Markdown and JSON agreed on every score and justification. This check found no transcription requiring correction.
- Victor's account of when he chose or revised scores, any AI role, and prior access to B's scores or outcomes 
On December 7th and 8th, 2026, went over all 20 specs. AI used to summarize the structure of some of the specs. Used to summarize the reach of some of the specs. Also used for explaning some termnology. No access to B's scores or outcomes. 
______________________________
- Ayman's account of when he chose or revised scores, any AI role, and prior access to A's scores or outcomes
I asked an AI coding assistant to help me grade the 20 annotations. I used it to explain and summarize terminology.
- Frozen v1.0 adopts the existing five anchors and missing-value rules. S15 and S17 apply the existing distinction between defining a task and specifying a measurable acceptance condition. S05 distinguishes a term with two readings from a pass/fail observation. S01, S08 and S11 use the existing criteria for implementation context, test procedure and clarity. All 20 profiles carry forward without anchor-triggered rescoring.

**Supplemental evidence for S01**

Codex added these source pointers on December 8 for three ratings where Victor gave a reason without line numbers. Both reviewers agreed on each score.

| Dimension | Score | Evidence in the captured specification |
|---|---:|---|
| Requirements and scope | 1 | Line 16 promises an entity traversal order. Lines 19–27 enumerate API calls but leave the sequence open. [Source](../output/rubric_pilot/1a843dcb5c37/S01.md#L16-L27) |
| Testable acceptance criteria | 0 | The overview and API table give no observable outcome for a successful traversal. The remaining sections list references. [Source](../output/rubric_pilot/1a843dcb5c37/S01.md#L14-L41) |
| Verification guidance | 0 | The guide names operations, a README and API references. It supplies no test setup or sequence with a result to inspect. [Source](../output/rubric_pilot/1a843dcb5c37/S01.md#L19-L41) |

If the team changes an anchor, log the change and identify all cases it affects, including earlier matches. [Rubric change log](../output/rubric_pilot/1a843dcb5c37/rubric_changes.md)
