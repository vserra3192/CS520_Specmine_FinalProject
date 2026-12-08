# Reviewer A — rubric v0.1

Use 0/1/2/U/NA. Leave unreviewed scores blank. Cite lines and justify every score.

## S01

Purpose: Jira Entity relationship and order of operation
Task type / scope: Management of Jira Entity
Context needed: Includes Jira API, Board API and Sprint API refrences
Initial impression (good/bad/mixed/uncertain) and reason: Bad, includes API reference Quick Guide section and related section, which I feel makes the API refrence section redundant. The Api Refrence also inclides a lot of N/A rows.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope |1|main goal is identifiable but the purpose remains ambiguous|
| acceptance_criteria |0|No testing or acceptence criteria available|
| clarity_conciseness |0|only one sentence (line 16) describing what the spec is for|
| references_constraints |2|contains references and documentation that entity could use (lines 30 - 41)|
| verification_guidance |0|seems to completely rely on related API refrences on how API calls should work|

Final label and reason: Bad, the spec lacks clear and distinct direction and usage. Score 3/10
Selected for 10-spec pilot? Contendor for BAD
Disagreement notes: 


## S02

Purpose: Stream Latency diagnostics must be clearly output and recorded
Task type / scope: Fix / small diagnostics feature: distinguish a frontend stall after first delta from upstream delay.
Context needed: The existing live-render window and visible-growth measurement are referenced but not defined in this change.
Initial impression (good/bad/mixed/uncertain) and reason: Mixed: useful diagnostic distinctions, but the timing boundary is unspecified.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 1 | Lines 3–10 and 19–22 define the stall and upstream-pending distinction, but line 8 does not define the bounded render window or what counts as continued growth. |
| acceptance_criteria | 1 | Lines 9–10, 16–17 and 21–22 give observable classifications and retained fields; line 8 leaves the decisive time/growth threshold unspecified. |
| clarity_conciseness | 1 | Lines 12–22 clearly separate provider correlation from classification, but “bounded live render window” (line 8) and “equivalent” categories (lines 9 and 21) leave interpretation open. |
| references_constraints | 1 | Lines 7–10 identify timing and correlation fields and lines 13–17 identify engine/platform constraints; no window value, configuration reference, or measurement contract is supplied in lines 1–22. |
| verification_guidance | 1 | Lines 6–22 provide scenario inputs and diagnostic outputs, but do not explain how to hold visible rendering stalled or measure the unspecified window. These are useful cases, not yet reproducible timing checks. |

Final label and reason: Mixed: the classification intent is useful, but its trigger and timing checks need definition. Score 5/10.
Selected for 10-spec pilot? Pending independent review and reconciliation.
Disagreement notes: Pending independent comparison; no disagreement adjudication recorded.


## S03

Purpose: Add deterministic iterative repository exploration that returns compact file-and-line citations.
Task type / scope: Feature / retrieval subsystem, covering an MCP tool, CLI entrypoint and evaluation integration.
Context needed: Existing retrieval engines and determinism contract are named; plan and tasks are companions, while the core output contract is present here.
Initial impression (good/bad/mixed/uncertain) and reason: Good: bounded behavior, explicit exclusions and executable verification commands.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 2 | Lines 16–35 define tool/CLI output, the default three-turn bound, saturation stop and side-effect restrictions; lines 41–46 explicitly exclude learned ranking and the model-based phase. |
| acceptance_criteria | 2 | Lines 22–39 specify citation syntax, byte stability, registry count and evaluation accounting, providing observable checks for the material requirements. |
| clarity_conciseness | 2 | Lines 16–19 and 24–31 consistently distinguish bounded exploration, deterministic retrieval and citation-only output; lines 41–46 separate later work without distracting duplication. |
| references_constraints | 2 | Lines 10–14 identify the existing retrieval substrate and ctx_compose path; lines 27–29 and 44–46 explain state/contract constraints, with related work linked in lines 55–58. |
| verification_guidance | 2 | Lines 36–37 specify repeated runs over a warm isolated index; lines 48–53 give targeted test commands and the evaluation invocation. The repeat-run assertion supplies the method behind the determinism criterion. |

Final label and reason: Good: behavior, boundaries and practical checks are specific enough to implement and review. Score 10/10.
Selected for 10-spec pilot? Pending independent review and reconciliation.
Disagreement notes: Pending independent comparison; no disagreement adjudication recorded.


## S04

Purpose: Display commit metadata, changed files and navigable diff previews.
Task type / scope: Feature / commit-details UI subsystem.
Context needed: The host history list and diff backend are assumed; the required user-facing contract is largely self-contained.
Initial impression (good/bad/mixed/uncertain) and reason: Good: concrete UI actions and exceptional cases make the feature easy to assess.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 2 | Lines 5–65 define metadata, file selection and diff modes; lines 69–108 cover stale responses, timeout, oversized diffs and binary files. |
| acceptance_criteria | 2 | Lines 80–86 specify stale-response suppression and a 30-second timeout; lines 96–108 specify the large-file threshold and exact binary message. Lines 132–156 make copy and summary outputs observable. |
| clarity_conciseness | 2 | Lines 9–17, 40–44 and 52–65 consistently separate user actions and expected results; the repeated scenario format organizes distinct behavior rather than adding filler. |
| references_constraints | 2 | Lines 12, 28 and 155–156 define the displayed data; lines 80–108 supply asynchronous and payload constraints. These provide sufficient context for the stated UI scope without requiring extra links. |
| verification_guidance | 2 | Lines 54–60, 80–86 and 118–124 specify actions, conditions and observations: open/toggle a diff, switch before a request completes, and navigate chunks by keyboard. These scenarios serve as both acceptance evidence and usable manual checks. |

Final label and reason: Good: detailed interaction and failure behavior support implementation and manual verification. Score 10/10.
Selected for 10-spec pilot? Pending independent review and reconciliation.
Disagreement notes: Pending independent comparison; no disagreement adjudication recorded.


## S05

Purpose: Introduce interchangeable SMTP and Resend mail transports while preserving existing mailing behavior.
Task type / scope: Refactor and feature / backend mailing subsystem.
Context needed: Existing MailingService behavior and template compilation are assumed; the interface, environment variables and test doubles are specified.
Initial impression (good/bad/mixed/uncertain) and reason: Good: detailed compatibility requirements, failure cases and isolated tests, with a few inconsistent claims.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 2 | Lines 20–51 and 72–77 define selection, defaults, disabled delivery and failure behavior; lines 121–141 define the service boundary and transport interface. |
| acceptance_criteria | 1 | Lines 20–51 and 98–111 give concrete delivery and failure outcomes, but SC-005 (line 151) claims both provider paths are exercised with mailing disabled, while lines 50–51 and 91 explicitly bypass transport calls. |
| clarity_conciseness | 1 | Lines 121–141 name responsibilities precisely, but line 151 conflates file rendering with provider execution; lines 76 and 100–102 also need to distinguish stateless sends from cached verification state. |
| references_constraints | 2 | Lines 137–141 define the interface, option fields and injection token; lines 156–161 specify SDK/runtime assumptions, existing configuration and the backend-only boundary. |
| verification_guidance | 2 | Lines 16, 31 and 46 give environment setup, send actions and delivery/file observations; lines 83–115 identify mocks and precise assertions for service and provider tests. |

Final label and reason: Good overall: strong implementation and test guidance, but the disabled-mode success claim needs correction. Score 8/10.
Selected for 10-spec pilot? Pending independent review and reconciliation.
Disagreement notes: Pending independent comparison; no disagreement adjudication recorded. Prior exposure: this case’s downstream history/outcome was discussed before scoring. This is a snapshot assessment, not a blinded baseline; obtain a fresh blinded review before using it in prospective analysis.


## S06

Purpose: Support named tailnet profiles with API-key or OAuth credentials and deterministic configuration precedence.
Task type / scope: Feature / CLI configuration and authentication subsystem.
Context needed: Existing legacy configuration and OAuth lifecycle commands are assumed; the new profile shape and precedence are explained.
Initial impression (good/bad/mixed/uncertain) and reason: Good: explicit schema, precedence, persistence and failure cases.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 2 | Lines 3–4 define valid profile shapes and canonical persistence; lines 32–53 define resolution and missing-credential behavior, and lines 55–85 cover profile mutations. |
| acceptance_criteria | 2 | Lines 18–30 specify validation and stored representation; lines 35–53 specify source precedence; lines 64–85 provide observable mutation and rejection outcomes. |
| clarity_conciseness | 2 | Lines 4, 33 and 78–85 consistently distinguish persistent profile state from effective runtime values and preserve the active-profile invariant. |
| references_constraints | 2 | Lines 4 and 33 give field names and precedence, lines 36–40 supply flags/environment names, and lines 69–75 provide concrete command forms. |
| verification_guidance | 2 | Lines 69–81 provide commands and persisted-state checks; lines 90–101 name unit and integration cases. The upsert/next-execution scenarios give a practical procedure in addition to the acceptance outcomes. |

Final label and reason: Good: the configuration contract and checks cover both credential types and their main error paths. Score 10/10.
Selected for 10-spec pilot? Pending independent review and reconciliation.
Disagreement notes: Pending independent comparison; no disagreement adjudication recorded.


## S07

Purpose: Keep source-file access available for completed specs and add a sidebar source action.
Task type / scope: Fix and small UI feature / spec viewer footer and sidebar.
Context needed: The existing editSource message and VS Code tree items are identified; no essential external behavior is needed for this narrow change.
Initial impression (good/bad/mixed/uncertain) and reason: Good: concise requirements with clear exclusions and directly checkable interactions.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 2 | Lines 11–13 define which controls remain and the sidebar addition; lines 27–30 exclude label/behavior and context-menu changes. |
| acceptance_criteria | 2 | Lines 19–25 specify the completion state, visible/hidden actions and the raw Markdown file opened by the sidebar action. |
| clarity_conciseness | 2 | Lines 11–13 distinguish MUST from SHOULD and lines 29–30 clearly limit the change; terminology is consistent across the two UI surfaces. |
| references_constraints | 2 | Lines 7 and 29 identify the current display:none cause and editSource message; lines 24–25 specify document types and the VS Code target. |
| verification_guidance | 2 | Lines 19–25 provide a manual setup/action/observation sequence: open a completed spec, inspect footer controls, hover a sidebar document and open its source. These same scenarios also supply acceptance evidence. |

Final label and reason: Good: a small change with sufficient boundaries and verification detail. Score 10/10.
Selected for 10-spec pilot? Pending independent review and reconciliation.
Disagreement notes: Pending independent comparison; no disagreement adjudication recorded.


## S08

Purpose: Run project-specific Semgrep rules and convert filtered results into review findings.
Task type / scope: Feature / small static-analysis adapter; a partial change to an existing review system.
Context needed: The ReviewFinding schema and complete five-rule clean_code ruleset are not included; integration details require those companions.
Initial impression (good/bad/mixed/uncertain) and reason: Mixed: focused scenarios, but only part of the finding-mapping contract is given.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 1 | Lines 5–29 define filtering, missing-tool behavior and clean results, but lines 9–11 define only tool/category fields rather than the complete mapping to ReviewFinding. |
| acceptance_criteria | 1 | Lines 15–29 give precise filtering, error and empty-list outcomes; lines 9–11 leave any required finding location, message and severity mapping unspecified. |
| clarity_conciseness | 2 | Lines 7–29 use short, consistent given/when/then scenarios that separate normal output, filtering and failure without distracting repetition. |
| references_constraints | 1 | Lines 5, 9–11 and 27 identify the ruleset, one rule and output type, but do not locate or describe the full ruleset or finding schema. |
| verification_guidance | 2 | Lines 9–17 provide synthetic result inputs and calls to run_semgrep; lines 21–29 specify unavailable-tool and no-match setups with output assertions. This is usable adapter-test guidance despite the incomplete mapping contract. |

Final label and reason: Mixed: useful adapter tests and clear filtering, but the output mapping needs more context. Score 7/10.
Selected for 10-spec pilot? Pending independent review and reconciliation.
Disagreement notes: Pending independent comparison; no disagreement adjudication recorded.


## S09

Purpose: Add editable OS identity files and dynamically loaded Markdown skills.
Task type / scope: Feature / kernel prompt construction, identity and skill-loading subsystem.
Context needed: Kernel prompt, frontmatter parser and IPC paths are named; missing-file, malformed-file and runtime refresh policies need definition.
Initial impression (good/bad/mixed/uncertain) and reason: Mixed: concrete formats and architecture, but lifecycle and checking details are incomplete.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 1 | Lines 54–79 and 109–126 define loading and onboarding, but do not specify missing/malformed-file handling; boot-only scanning (line 109) does not explain next-interaction availability of newly created skills (line 126). |
| acceptance_criteria | 1 | Lines 74–79 and 109–113 make ordering and loading observable, but lines 111–112 do not define matching behavior or conflict resolution, and line 126 lacks a refresh condition. |
| clarity_conciseness | 1 | Lines 19 and 85 clearly distinguish identity, skills and tools, but lines 109 and 126 leave inconsistent lifecycle implications for when a new skill becomes available. |
| references_constraints | 2 | Lines 23, 54, 60–79 and 89–105 provide paths, order and a frontmatter example; lines 128–133 identify concrete integration points and dependencies. |
| verification_guidance | 0 | Inspected loading, self-expansion and dependency sections (lines 52–79 and 107–139): they describe intended operation but give no validation procedure, test cases or checking instructions for prompt injection or skill discovery. |

Final label and reason: Mixed: useful architecture and examples, but runtime edge cases and verification guidance are missing. Score 5/10.
Selected for 10-spec pilot? Pending independent review and reconciliation.
Disagreement notes: Pending independent comparison; no disagreement adjudication recorded.


## S10

Purpose: Recover stalled online AI game seats through an authoritative server watchdog and structured incident feedback.
Task type / scope: Fix / game-server recovery, interaction handling and frontend fallback subsystem.
Context needed: The Chinese-language text identifies server, commands and feedback pipeline; watchdog thresholds, step limits and incident-key/cooldown definitions are incomplete.
Initial impression (good/bad/mixed/uncertain) and reason: Mixed: strong recovery safeguards and scenarios, but important operating limits remain open.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 1 | Lines 7–32 prohibit human-turn recovery and require state checks after every advance; lines 9, 31 and 53–77 leave triggering thresholds, maximum steps and cooldown/key policy undefined. |
| acceptance_criteria | 1 | Lines 13–16, 28–32 and 75–78 provide observable safety and deduplication outcomes, but the threshold and cooldown cases cannot be judged at their boundaries without values or configuration references. |
| clarity_conciseness | 1 | Lines 21–32 clearly distinguish unblocking from follow-up advancement; lines 53–77 use incident, threshold and cooldown without defining their identity or duration, affecting interpretation. |
| references_constraints | 1 | Lines 4, 24, 43 and 58–59 identify GameTransportServer, recovery commands and feedback fields; lines 75–76 lack a contract for the deduplication key and cooldown. |
| verification_guidance | 1 | Lines 38–44 supply useful unsatisfiable-choice fixtures and lines 84–93 supply frontend observations, but watchdog and repeat-incident scenarios (lines 7–10 and 55–77) omit the timing/configuration needed to reproduce the complete recovery protocol. |

Final label and reason: Mixed: meaningful safety behavior, but timing and incident identity need precise definitions. Score 5/10.
Selected for 10-spec pilot? Pending independent review and reconciliation.
Disagreement notes: Pending independent comparison; no disagreement adjudication recorded.


## S11

Purpose: Support multi-statement SQL batches and reset pooled SQL Server sessions safely.
Task type / scope: Fix / database query execution and connection-pool subsystem.
Context needed: An attached MSSQL database and existing protocol parser are assumed; session and transaction boundaries are explained.
Initial impression (good/bad/mixed/uncertain) and reason: Good: concrete queries, error behavior and transaction-sensitive cleanup tests.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 2 | Lines 102–111 specify first-result selection, pre-result errors, protocol handling and pool resets; lines 72–85 distinguish autocommit from pinned transactions. |
| acceptance_criteria | 2 | Lines 20–22, 51–66 and 82–86 give observable results for successful batches, errors, no-result batches and reset failure; lines 103–104 delimit the first-result contract. |
| clarity_conciseness | 1 | Lines 102–111 are specific, but the broad “intermediate statement” wording in lines 43 and 51 is narrower in FR-003 (line 104: before a result set); “without timeout issues” in line 93 also lacks a bound. |
| references_constraints | 2 | Lines 74–76 explain reset timing and session isolation; lines 125–128 identify protocol assumptions, parser capability and the mssql_exec boundary. |
| verification_guidance | 2 | Lines 16, 32, 47, 62 and 78 provide executable query examples and expected observations, including checking the same pooled connection for leaked temp tables. Lines 82–86 extend these to transaction and reset-failure cases. |

Final label and reason: Good: implementable core behavior and realistic checks, with some wording to tighten around error scope. Score 9/10.
Selected for 10-spec pilot? Pending independent review and reconciliation.
Disagreement notes: Pending independent comparison; no disagreement adjudication recorded.


## S12

Purpose: Keep the selected session visible after background reordering without hijacking user-driven navigation.
Task type / scope: Fix / session-list scrolling and pure change-fingerprint helper.
Context needed: DOM addressing, state fields and helper signature are supplied; the surrounding session-list implementation is assumed.
Initial impression (good/bad/mixed/uncertain) and reason: Good: unusually explicit positive, negative and first-mount cases.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 2 | Lines 3–20 enumerate triggering and non-triggering changes; lines 68–93 define mount handling and separate the helper from consumer responsibility. |
| acceptance_criteria | 2 | Lines 39–66 and 73–84 specify no-scroll and one-shot cases; lines 95–125 define exact null/equality/change outcomes for the helper. |
| clarity_conciseness | 2 | Lines 13–20 and 89–93 clearly separate missing DOM, changed selection and changed position. The many scenarios cover distinct boundary conditions rather than conflicting rules. |
| references_constraints | 2 | Lines 20, 86–93 and 127–132 supply scroll options, helper inputs, ref responsibility and DOM attribute addressing, including the dnd-kit constraint. |
| verification_guidance | 2 | Lines 103–125 prescribe paired helper calls with controlled field changes and comparison of returned strings; lines 73–84 give mount setup and scroll observations. These are reproducible checks as well as acceptance scenarios. |

Final label and reason: Good: precise state transitions and negative cases support reliable implementation and testing. Score 10/10.
Selected for 10-spec pilot? Pending independent review and reconciliation.
Disagreement notes: Pending independent comparison; no disagreement adjudication recorded.


## S13

Purpose: Restore the editor route and local board draft after refresh while locking edits during restoration.
Task type / scope: Fix / small frontend routing and draft-restoration feature.
Context needed: Existing local draft persistence is assumed; route literal and storage implementation remain design choices, while user-visible behavior is supplied.
Initial impression (good/bad/mixed/uncertain) and reason: Good: clear exclusions and observable refresh/navigation behavior, with limited test setup.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 2 | Lines 10–18 specify routing, local persistence and restoration locking; lines 20–25 explicitly exclude backend storage, router migration and export changes. |
| acceptance_criteria | 2 | Lines 29–38 define visible route, refresh, no-flash, restored-content, mutation-lock and back/forward outcomes for the material behavior. |
| clarity_conciseness | 2 | Lines 5–6, 10–18 and 29–38 consistently distinguish retaining the editor view from restoring content, with concise boundaries and no distracting repetition. |
| references_constraints | 2 | Lines 10–17 identify the static URL and existing local persistence; lines 22–25 delimit backend, framework and UI constraints. The stated small feature does not require a new storage contract. |
| verification_guidance | 1 | Lines 29–38 suggest manual refresh/navigation checks and line 39 names pnpm run ci, but no setup explains how to hold restore pending and verify the mutation lock or detect the transient landing flash. |

Final label and reason: Good: clear behavior and scope; restoration-race verification needs a concrete setup. Score 9/10.
Selected for 10-spec pilot? Pending independent review and reconciliation.
Disagreement notes: Pending independent comparison; no disagreement adjudication recorded. Prior exposure: this case’s downstream history/outcome was discussed before scoring. This is a snapshot assessment, not a blinded baseline; obtain a fresh blinded review before using it in prospective analysis.


## S14

Purpose: Document project-aware command resolution, overrides and command families in a reference page.
Task type / scope: Documentation / one operations reference page.
Context needed: The page must be derived from three named source areas; the required resolution chain and content are supplied here.
Initial impression (good/bad/mixed/uncertain) and reason: Good: a documentation task with explicit destination, sources and required content.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 2 | Lines 5–13 specify the page path, resolution topics, command coverage and authoritative implementation sources; lines 27–30 enumerate major command families. |
| acceptance_criteria | 2 | Lines 7–11 and 23–30 identify concrete content that can be checked for presence, including the complete precedence chain and override explanations, despite the subjective “understands” scenario headings. |
| clarity_conciseness | 2 | Lines 7–10 define project-aware behavior and give an ordered precedence chain; lines 27–30 replace a vague command reference with named families. |
| references_constraints | 2 | Lines 8–13 specify flags, environment variables, config location, implementation modules and ProjectAwareLocalRoots, giving purposeful sources for the documentation. |
| verification_guidance | 2 | Lines 13 and 17–30 direct source-based review and inspection of the produced page for precedence, overrides and command coverage. For this documentation scope, those content checks are an appropriate verification method. |

Final label and reason: Good: bounded documentation deliverable with concrete content checks and implementation sources. Score 10/10.
Selected for 10-spec pilot? Pending independent review and reconciliation.
Disagreement notes: Pending independent comparison; no disagreement adjudication recorded.


## S15

Purpose: Clean up sidebar icons and Create-Spec controls, labels and responsive layout.
Task type / scope: UI fix and cleanup / sidebar title bar and Create-Spec webview.
Context needed: VS Code menu groups, codicons, message names, CSS selectors and known test exclusions are identified.
Initial impression (good/bad/mixed/uncertain) and reason: Good: specific removal scope and practical source/UI checks, with an imprecise responsive boundary.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 1 | Lines 9–14 specify icons, menu groups, complete control removal and unchanged option value; line 15 does not define the minimum supported width or breakpoint for the responsive requirement. |
| acceptance_criteria | 1 | Lines 19–23 provide exact icon, grouping, search and label/build checks; line 24 uses “narrow panel width” without a numerical test width or supported range. |
| clarity_conciseness | 2 | Lines 9–15 consistently distinguish glyph from color, visible label from option value, and removal from remaining artifacts; lines 28–31 explain assumptions without obscuring the change. |
| references_constraints | 2 | Lines 10–15 and 28–31 identify menu contribution structure, message contracts, layout selectors, icon choices and the existing option-title rendering path. |
| verification_guidance | 2 | Lines 19–24 prescribe package.json inspection, a specific repository-wide search, compile/test commands and a resize observation. These methods are reproducible for most of the change, though the width criterion needs tightening. |

Final label and reason: Good overall: actionable cleanup and checks, with the supported narrow-width range still to define. Score 8/10.
Selected for 10-spec pilot? Pending independent review and reconciliation.
Disagreement notes: Pending independent comparison; no disagreement adjudication recorded.


## S16

Purpose: Encrypt enrolled face descriptors using Secret Service keys and preserve encryption during removal.
Task type / scope: Security feature / CLI enrollment, key rotation and descriptor removal; partial change.
Context needed: The encrypted-store format and existing PAM helper contract are not supplied; atomic key/store update behavior needs clarification.
Initial impression (good/bad/mixed/uncertain) and reason: Mixed: important success and failure cases are named, but safe rotation details are incomplete.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 1 | Lines 6–17 specify rotation, Secret Service failure and migration; line 9 registers a new key before finishing the store update without defining recovery from a write/encryption failure. |
| acceptance_criteria | 1 | Lines 12–13 and 27–28 provide observable non-destructive error outcomes, but lines 9 and 17 give no pass/fail preservation rule for a failed store write after key registration. |
| clarity_conciseness | 2 | Lines 6–9 and 22–24 clearly distinguish rotating during enrollment from reusing the key during removal; the prose is compact and consistent. |
| references_constraints | 1 | Lines 7–9 identify the service name, AES-256-GCM and key length; lines 17 and 20 refer to an encrypted format and helper compatibility without defining or linking that contract. |
| verification_guidance | 1 | Lines 6, 12–17 and 23–28 identify commands and failure cases, but do not give a fixture or inspection method for checking encryption, old/new key compatibility or failure atomicity. |

Final label and reason: Mixed: clear security intent, but persistence safety and reproducible validation need more detail. Score 6/10.
Selected for 10-spec pilot? Pending independent review and reconciliation.
Disagreement notes: Pending independent comparison; no disagreement adjudication recorded.


## S17

Purpose: Visualize existing tool usage, response sizes, failures, latency and activity over time in the dashboard.
Task type / scope: Feature / usage aggregation backend and dashboard UI subsystem.
Context needed: Existing activity API, model paths and token-savings source are identified; performance/freshness bounds and some aggregation choices remain open.
Initial impression (good/bad/mixed/uncertain) and reason: Mixed: substantial scenarios and integration detail, but key performance claims are unmeasured.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 1 | Lines 98–115 and 148–161 define v1, privacy, filtering and exclusions, but lines 105 and 109 leave the high percentile and freshness bound unstated. |
| acceptance_criteria | 1 | Lines 31–33, 62–63 and 77–78 give observable graph/filter results; lines 129–130 leave “measurably delay,” “fast bound” and “large activity log” without measurable limits or workloads. |
| clarity_conciseness | 1 | Lines 14 and 110 clearly distinguish bytes from tokens, but line 16 promises O(1) read/write aggregation while lines 105 and 109 require windowed percentile statistics without clarifying approximation or cost assumptions. |
| references_constraints | 2 | Lines 137–146 identify ActivityRecord fields, the stats endpoint, Vue views, backend files and token metrics; lines 98–101 specify local-data and concurrency constraints. |
| verification_guidance | 1 | Lines 27, 43, 58 and 73 suggest populated-log comparisons and UI actions, and line 115 names API tests/Playwright; they do not supply a benchmark workload, freshness check or timing budget for the central performance requirement. |

Final label and reason: Mixed: strong functional coverage and references, but performance and aggregation details need refinement. Score 6/10.
Selected for 10-spec pilot? Pending independent review and reconciliation.
Disagreement notes: Pending independent comparison; no disagreement adjudication recorded.


## S18

Purpose: Allow approved packages to contribute declarative EventWriter routing and catalog refresh contracts.
Task type / scope: Feature and architectural refactor / ingestion registry and catalog pipeline.
Context needed: Existing package metadata, ownership policy and platform-engine contracts are assumed; their schema and conflict rules are not supplied.
Initial impression (good/bad/mixed/uncertain) and reason: Mixed: explicit safety boundaries and failure behavior, but central contribution contracts remain abstract.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 1 | Lines 3–8, 31–54 and 81–96 define approval, persistence and engine boundaries; lines 51–54 and 69–73 do not define the accepted contribution schema or route-conflict/ownership rules. |
| acceptance_criteria | 1 | Lines 18–22, 62–67 and 86–91 make inert, rejected and retained-snapshot outcomes observable, but “valid,” “conflicts” and “bounded” (lines 11, 63 and 83) lack criteria for constructing or judging boundary cases. |
| clarity_conciseness | 2 | Lines 31–35 distinguish submitted contracts from runtime calls, and lines 81–84 distinguish declarative mappings from executable uploads; terminology and architectural boundaries remain consistent. |
| references_constraints | 1 | Lines 33, 51–54, 94–96 and 119–121 identify CNPG, snapshot fields, Broadway and artifact delivery constraints; no schema, engine catalog or reserved-namespace reference is provided for the central metadata interface. |
| verification_guidance | 1 | Lines 44–48 and 62–67 identify offline and invalid-refresh checks, but lines 10–16 and 75–90 lack concrete valid/invalid package fixtures or subject-policy examples sufficient to reproduce registry validation. |

Final label and reason: Mixed: sound architectural intent, but contract schemas and executable validation examples are needed. Score 6/10.
Selected for 10-spec pilot? Pending independent review and reconciliation.
Disagreement notes: Pending independent comparison; no disagreement adjudication recorded.


## S19

Purpose: Increase unit-test coverage of the template domain to at least 80 percent.
Task type / scope: Testing / template-domain services, authorization, licensing and resolvers.
Context needed: Target files and test stack are named; representative existing tests and a coverage command/configuration are not supplied.
Initial impression (good/bad/mixed/uncertain) and reason: Mixed: explicit file scope, but coverage measurement and required behavioral assertions are thin.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 1 | Lines 7–8 and 16–30 bound the file scope precisely, but lines 32–36 only suggest branch coverage and do not identify the material behaviors or authorization cases the new tests must assert. |
| acceptance_criteria | 1 | Line 4 provides an 80-percent target, but only the baseline (line 12) is explicitly statements; lines 32–36 mention branches without defining the target metric, denominator or acceptance command. |
| clarity_conciseness | 1 | Lines 7–8 and 16–30 are concrete and easy to follow; the relationship between the general coverage target (line 4), statement baseline (line 12) and branch emphasis (line 36) remains ambiguous. |
| references_constraints | 1 | Lines 33–35 identify Vitest 4.x, NestJS and defaultMockerFactory, but do not point to a representative existing test or coverage configuration needed to make the target consistent. |
| verification_guidance | 1 | Lines 32–36 offer a mocking approach and branch focus, but no test/coverage invocation, fixtures or expected assertions explain how to validate the new suite and its coverage target. |

Final label and reason: Mixed: useful work inventory, but the coverage contract and test expectations need to be specified. Score 5/10.
Selected for 10-spec pilot? Pending independent review and reconciliation.
Disagreement notes: Pending independent comparison; no disagreement adjudication recorded.


## S20

Purpose: Classify signature-related errors as model errors within the existing error-code system.
Task type / scope: Fix / small error-classification change within an existing classifier.
Context needed: The existing classifier is assumed; matching rules for several listed codes and overlapping errors are not supplied.
Initial impression (good/bad/mixed/uncertain) and reason: Mixed: concise examples for the new matches, but precedence and retry verification are incomplete.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 1 | Lines 4 and 7–24 define signature, deadline, turn-limit and fallback cases, but do not resolve an error that both wraps DeadlineExceeded and contains a signature string. |
| acceptance_criteria | 1 | Lines 7–24 specify exact returned enums for individual inputs; line 4 also promises prevention of learning-based retries without a corresponding retry assertion or overlapping-match outcome. |
| clarity_conciseness | 2 | Lines 14–20 explicitly separate snake_case and camelCase spellings, and lines 6–24 use consistent classifier input/output scenarios without filler. |
| references_constraints | 1 | Line 4 supplies the six code mappings and lines 7–8 name wrapped-context handling, but no matching/precedence contract is given for ErrToolError or ErrIdleTimeout or the downstream retry gate. |
| verification_guidance | 2 | Lines 7–24 give directly constructible classifier inputs and expected enum assertions, including both signature spellings and an unknown-error control. These scenarios are sufficient unit-check guidance for the narrow classification change, though not for retry integration. |

Final label and reason: Mixed: straightforward unit cases for the new strings, but classification precedence and retry behavior need clarification. Score 7/10.
Selected for 10-spec pilot? Pending independent review and reconciliation.
Disagreement notes: Pending independent comparison; no disagreement adjudication recorded.
