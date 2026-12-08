# Reviewer B — rubric v0.1

Use 0/1/2/U/NA. Leave unreviewed scores blank. Cite lines and justify every score.

## S01

Purpose: Document Jira Agile entity relationships and the order of operations for the Jira Agent.
Task type / scope: Documentation / operations SOP for Jira MCP tools. Entity relationship and traversal order for Project, Board, Sprint, Issue, and Backlog
Context needed: Companion architecture.md and MCP README are linked; the claimed order of operations is not present in this text.
Initial impression (good/bad/mixed/uncertain) and reason: Bad: Title and overview promise relationships and order of operations, but the body is mostly an API lookup table with many N/A cells and no executable checks.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 1 | Lines 16 and 19–27 identify the topic and list API calls, but the promised order of operations (line 16) is never specified, so implementable behavior remains incomplete. |
| acceptance_criteria | 0 | Inspected overview and API sections (lines 14–27): no pass/fail conditions, scenarios, or observable outcomes are stated. |
| clarity_conciseness | 0 | Line 16 is the only behavioral sentence; lines 30–41 duplicate a Related heading and leave the SOP purpose ambiguous relative to the API table. |
| references_constraints | 1 | Lines 32–35 and 41 name useful external/API and architecture links, but those links are required to supply the missing order-of-operations content rather than supporting a self-contained SOP. |
| verification_guidance | 0 | No setup, action, or inspection procedure appears anywhere in lines 1–41; the text relies entirely on external API docs. |

Final label and reason: Bad: Insufficient direction for implementation or review. Score 2/10.
Selected for 10-spec pilot? Yes
Disagreement notes: 


## S02

Purpose: Distinguish a visible frontend stall after first delta from upstream/provider delay in stream latency diagnostics.
Task type / scope: Fix / diagnostics classification for streaming conversations. Classification labels and retained diagnostic fields after firstDeltaAt
Context needed: Bounded live render window and visible-growth measurement are referenced but not defined here.
Initial impression (good/bad/mixed/uncertain) and reason: Mixed: Useful stall vs upstream distinction, but the decisive timing threshold is unspecified.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 1 | Lines 3–10 and 19–22 define the stall and upstream-pending distinction, but line 8 does not define the bounded render window or what counts as continued growth. |
| acceptance_criteria | 1 | Lines 9–10 and 21–22 give observable classification outputs and retained fields; the decisive time/growth threshold on line 8 remains open. |
| clarity_conciseness | 1 | Lines 12–17 cleanly separate provider correlation from classification, but 'bounded live render window' (line 8) and 'equivalent' categories (lines 9 and 21) leave interpretation open. |
| references_constraints | 1 | Lines 7–10 and 13–17 identify timing fields and engine/platform constraints, but no window value, config key, or measurement contract is supplied. |
| verification_guidance | 1 | Lines 6–22 provide scenario inputs and diagnostic outputs, yet do not explain how to hold visible rendering stalled or measure the unspecified window. |

Final label and reason: Mixed: Clear diagnostic intent, incomplete trigger definition. Score 5/10.
Selected for 10-spec pilot? No
Disagreement notes: 


## S03

Purpose: Add a bounded, deterministic iterative exploration tool that returns stable file:line citations.
Task type / scope: Feature / retrieval MCP tool, CLI entrypoint, and evaluation arm. ctx_explore loop, citation contract, registry wiring; learned ranking and model explorer deferred
Context needed: Existing retrieval engines and ctx_compose are named; plan/tasks are companions while the core contract is present here.
Initial impression (good/bad/mixed/uncertain) and reason: Good: Bounded behavior, explicit exclusions, and executable verification commands.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 2 | Lines 16–35 define tool/CLI output, default three-turn bound, saturation stop, and side-effect restrictions; lines 41–46 explicitly exclude learned ranking and the model-based phase. |
| acceptance_criteria | 2 | Lines 22–39 specify citation syntax, byte stability, registry count, and evaluation accounting with observable checks for the material requirements. |
| clarity_conciseness | 2 | Lines 16–19 and 24–31 consistently distinguish bounded exploration, deterministic retrieval, and citation-only output without distracting duplication. |
| references_constraints | 2 | Lines 10–14 identify the existing retrieval substrate and ctx_compose path; lines 27–29 and 55–58 supply contract and issue links. |
| verification_guidance | 2 | Lines 36–37 and 48–53 give repeated-run assertions over a warm isolated index plus targeted cargo/test and eval commands. |

Final label and reason: Good: Behavior, boundaries, and checks are specific enough to implement and review. Score 10/10.
Selected for 10-spec pilot? Yes
Disagreement notes: 


## S04

Purpose: Show commit metadata, changed files, and navigable unified/split diff previews.
Task type / scope: Feature / commit-details UI subsystem. Metadata panel, file list, diff modes, async/timeout/binary/large-diff handling, copy utilities
Context needed: Host history list and diff backend are assumed; user-facing contract is largely self-contained.
Initial impression (good/bad/mixed/uncertain) and reason: Good: Concrete UI actions and exceptional cases make the feature easy to assess.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 2 | Lines 5–65 define metadata, file selection, and diff modes; lines 69–108 cover stale responses, timeout, oversized diffs, and binary files. |
| acceptance_criteria | 2 | Lines 80–86 specify stale-response suppression and a 30-second timeout; lines 96–108 specify the large-file threshold and exact binary message. |
| clarity_conciseness | 2 | Lines 9–17, 40–44, and 52–65 consistently separate user actions and expected results; the repeated scenario format organizes distinct behavior. |
| references_constraints | 2 | Lines 12, 28, and 155–156 define displayed data; lines 80–108 supply asynchronous and payload constraints sufficient for the stated UI scope. |
| verification_guidance | 2 | Lines 54–60, 80–86, and 118–124 specify actions, conditions, and observations (open/toggle diff, switch before completion, keyboard chunk navigation). |

Final label and reason: Good: Detailed interaction and failure behavior support implementation and manual verification. Score 10/10.
Selected for 10-spec pilot? Yes
Disagreement notes: 


## S05

Purpose: Migrate mailing from a single SMTP transport to a swappable SMTP/Resend provider abstraction selected by environment variable.
Task type / scope: Refactor and feature / backend mailing subsystem. IMailTransport, SmtpProvider, ResendProvider, env selection, disabled/dev paths; MailingService signatures unchanged
Context needed: Existing MailingService and template compilation are assumed; interface, env vars, and test doubles are specified here.
Initial impression (good/bad/mixed/uncertain) and reason: Good: Strong compatibility requirements, edge cases, and isolated provider/service tests.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 2 | Lines 20–51 and 70–77 define provider selection, SMTP default, disabled delivery, and failure behavior; lines 121–141 bound the service/transport split. |
| acceptance_criteria | 2 | Lines 20–51 give concrete Given/When/Then delivery and failure outcomes; lines 145–152 add measurable success checks, including no direct provider imports and isolated unit suites. |
| clarity_conciseness | 2 | Lines 121–141 and 137–141 name responsibilities and entities precisely; clarifications on lines 165–168 resolve retry and verify timing without contradiction. |
| references_constraints | 2 | Lines 137–141 define the interface, option fields, and injection token; lines 156–161 specify SDK/runtime assumptions and the backend-only boundary. |
| verification_guidance | 2 | Lines 16, 31, and 46 give env setup, send actions, and observations; lines 83–115 identify mocks and precise assertions for service and provider tests. |

Final label and reason: Good: Implementable transport abstraction with thorough tests and edge cases. Score 10/10.
Selected for 10-spec pilot? Yes
Disagreement notes: 


## S06

Purpose: Support named multi-tailnet config profiles with API-key or OAuth credentials and deterministic credential precedence.
Task type / scope: Feature / CLI configuration and authentication subsystem. Profile schema, persistence, config commands, runtime resolution for API-key and OAuth flows
Context needed: Legacy flat config and OAuth lifecycle commands are assumed; new profile shape and precedence are explained.
Initial impression (good/bad/mixed/uncertain) and reason: Good: Explicit schema, precedence, persistence, and failure cases.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 2 | Lines 3–4 define valid profile shapes and canonical persistence; lines 32–53 define resolution and missing-credential behavior; lines 55–85 cover profile mutations. |
| acceptance_criteria | 2 | Lines 18–30 specify validation and stored representation; lines 35–53 specify source precedence; lines 64–85 provide observable mutation and rejection outcomes. |
| clarity_conciseness | 2 | Lines 4, 33, and 78–85 consistently distinguish persistent profile state from effective runtime values and preserve the active-profile invariant. |
| references_constraints | 2 | Lines 4 and 33 give field names and precedence; lines 36–40 supply flags/environment names; lines 69–75 provide concrete command forms. |
| verification_guidance | 2 | Lines 69–81 provide commands and persisted-state checks; lines 90–101 name unit and integration cases across both auth shapes. |

Final label and reason: Good: Configuration contract and checks cover both credential types and main error paths. Score 10/10.
Selected for 10-spec pilot? Yes
Disagreement notes: 


## S07

Purpose: Keep Edit Source available for completed specs and add a sidebar Open Source action.
Task type / scope: Fix and small UI feature / spec viewer footer and sidebar. Footer visibility for completed specs; inline Open Source hover action; other completed-footer actions stay hidden
Context needed: Existing editSource message and VS Code tree items are identified; change is narrow and mostly self-contained.
Initial impression (good/bad/mixed/uncertain) and reason: Good: Concise requirements with clear exclusions and directly checkable interactions.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 2 | Lines 11–13 define which controls remain and the sidebar addition; lines 27–30 exclude label/behavior and context-menu changes. |
| acceptance_criteria | 2 | Lines 19–25 specify the completed state, visible/hidden actions, and that the sidebar action opens the raw Markdown file. |
| clarity_conciseness | 2 | Lines 11–13 distinguish MUST from SHOULD; lines 29–30 clearly limit the change; terminology is consistent across both UI surfaces. |
| references_constraints | 2 | Lines 7 and 29 identify the current display:none cause and editSource message; lines 24–25 specify document types and the VS Code editor target. |
| verification_guidance | 2 | Lines 19–25 provide a manual setup/action/observation sequence: open a completed spec, inspect footer controls, hover a sidebar document, and open its source. |

Final label and reason: Good: Small change with sufficient boundaries and verification detail. Score 10/10.
Selected for 10-spec pilot? No
Disagreement notes: 


## S08

Purpose: Invoke project-specific Semgrep clean_code rules and map filtered findings to ReviewFinding.
Task type / scope: Feature / static-analysis adapter within an existing review pipeline. run_semgrep filtering, tool_error handling, empty results; partial finding-mapping contract
Context needed: Full ReviewFinding schema and the complete five-rule ruleset are not included.
Initial impression (good/bad/mixed/uncertain) and reason: Mixed: Focused scenarios, but only part of the finding-mapping contract is given.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 1 | Lines 5–29 define filtering, missing-tool behavior, and clean results, but lines 9–11 define only tool/category fields rather than the complete ReviewFinding mapping. |
| acceptance_criteria | 1 | Lines 15–29 give precise filtering, error, and empty-list outcomes; lines 9–11 leave required location, message, and severity mapping unspecified. |
| clarity_conciseness | 2 | Lines 7–29 use short, consistent given/when/then scenarios that separate normal output, filtering, and failure without distraction. |
| references_constraints | 1 | Lines 5, 9–11, and 27 identify the ruleset, one sample rule, and output type, but do not locate the full ruleset or finding schema. |
| verification_guidance | 1 | Lines 9–29 describe synthetic inputs and expected outputs, but do not provide fixtures for all five rules or a command to run the adapter tests. |

Final label and reason: Mixed: Useful adapter scenarios and filtering, incomplete output mapping. Score 6/10.
Selected for 10-spec pilot? No
Disagreement notes: 


## S09

Purpose: Add editable OS identity files (SOUL and related) and dynamically loaded Markdown skills.
Task type / scope: Feature / kernel prompt construction, identity, and skill-loading subsystem. soul.md and related identity files, skills TOC/loading, built-in and self-expanding skills
Context needed: Kernel prompt, frontmatter parser, and IPC paths are named; missing/malformed-file and runtime refresh policies need definition.
Initial impression (good/bad/mixed/uncertain) and reason: Mixed: Concrete formats and architecture, but lifecycle edge cases and verification are incomplete.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 1 | Lines 54–79 and 109–126 define loading and onboarding, but missing/malformed-file handling is absent; boot-only scanning (line 109) conflicts with next-interaction availability of newly created skills (line 126). |
| acceptance_criteria | 1 | Lines 74–79 and 109–113 make ordering and loading observable, but trigger matching, conflicts, and refresh conditions are undefined. |
| clarity_conciseness | 1 | Lines 19 and 85 clearly distinguish identity, skills, and tools, but lines 109 and 126 leave inconsistent lifecycle implications. |
| references_constraints | 2 | Lines 23, 54, 60–79, and 89–105 provide paths, order, and a frontmatter example; lines 128–133 identify concrete integration points. |
| verification_guidance | 0 | Inspected loading, self-expansion, and dependency sections (lines 52–139): intended operation is described, but no validation procedure, tests, or checking instructions are given. |

Final label and reason: Mixed: Useful architecture and examples; runtime edge cases and verification missing. Score 5/10.
Selected for 10-spec pilot? No
Disagreement notes: 


## S10

Purpose: Recover stalled online AI game seats through an authoritative server watchdog and structured incident feedback.
Task type / scope: Fix / game-server recovery, interaction handling, and frontend fallback. Server-side AI recovery, two-phase unblock/advance, unsatisfiable-interaction fallbacks, feedback dedupe, frontend noise reduction
Context needed: Chinese-language text identifies server, commands, and feedback pipeline; watchdog thresholds, step limits, and incident-key/cooldown definitions are incomplete.
Initial impression (good/bad/mixed/uncertain) and reason: Mixed: Strong recovery safeguards and scenarios, but important operating limits remain open.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 1 | Lines 7–32 prohibit human-turn recovery and require state checks after every advance; lines 9, 31, and 53–77 leave triggering thresholds, maximum steps, and cooldown/key policy undefined. |
| acceptance_criteria | 1 | Lines 13–16, 28–32, and 75–78 provide observable safety and deduplication outcomes, but threshold and cooldown cases cannot be judged at their boundaries without values. |
| clarity_conciseness | 1 | Lines 21–32 clearly distinguish unblocking from follow-up advancement; lines 53–77 use incident, threshold, and cooldown without defining identity or duration. |
| references_constraints | 1 | Lines 4, 24, 43, and 58–59 identify GameTransportServer, recovery commands, and feedback fields; lines 75–76 lack a contract for the deduplication key and cooldown. |
| verification_guidance | 1 | Lines 38–44 supply useful unsatisfiable-choice fixtures and lines 84–93 supply frontend observations, but watchdog scenarios omit timing/configuration needed to reproduce the full protocol. |

Final label and reason: Mixed: Meaningful safety behavior; timing and incident identity need precise definitions. Score 5/10.
Selected for 10-spec pilot? No
Disagreement notes: 


## S11

Purpose: Support multi-statement SQL batches in mssql_scan and reset pooled SQL Server sessions safely.
Task type / scope: Fix / database query execution and connection-pool subsystem. First result-set selection, intermediate errors, empty batches, autocommit vs transactional pool reset
Context needed: Attached MSSQL database and existing protocol parser are assumed; session and transaction boundaries are explained.
Initial impression (good/bad/mixed/uncertain) and reason: Good: Concrete queries, error behavior, and transaction-sensitive cleanup tests.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 2 | Lines 102–111 specify first-result selection, pre-result errors, protocol handling, and pool resets; lines 72–85 distinguish autocommit from pinned transactions. |
| acceptance_criteria | 2 | Lines 20–22, 51–66, and 82–86 give observable results for successful batches, errors, no-result batches, and reset failure. |
| clarity_conciseness | 2 | Lines 12, 70–76, and 102–111 consistently separate result selection from pool-reset timing; edge cases on lines 90–96 align with the functional requirements. |
| references_constraints | 2 | Lines 74–76 explain reset timing and session isolation; lines 125–128 identify protocol assumptions, parser capability, and the mssql_exec boundary. |
| verification_guidance | 2 | Lines 16, 32, 47, 62, and 78 provide executable query examples and expected observations, including checking the same pooled connection for leaked temp tables. |

Final label and reason: Good: Implementable core behavior with realistic checks. Score 10/10.
Selected for 10-spec pilot? Yes
Disagreement notes: 


## S12

Purpose: Keep the selected session card visible after background reordering without hijacking user-driven navigation.
Task type / scope: Fix / session-list scrolling and pure change-fingerprint helper. Background re-sort scroll triggers, no-scroll cases, one-shot deep-link scroll, fingerprint helper, DOM addressing
Context needed: DOM addressing, state fields, and helper signature are supplied; surrounding session-list implementation is assumed.
Initial impression (good/bad/mixed/uncertain) and reason: Good: Unusually explicit positive, negative, and first-mount cases.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 2 | Lines 3–20 enumerate triggering and non-triggering changes; lines 68–93 define mount handling and separate the helper from consumer responsibility. |
| acceptance_criteria | 2 | Lines 39–66 and 73–84 specify no-scroll and one-shot cases; lines 95–125 define exact null/equality/change outcomes for the helper. |
| clarity_conciseness | 2 | Lines 13–20 and 89–93 clearly separate missing DOM, changed selection, and changed position across many distinct boundary scenarios. |
| references_constraints | 2 | Lines 20, 86–93, and 127–132 supply scroll options, helper inputs, ref responsibility, and DOM attribute addressing including the dnd-kit constraint. |
| verification_guidance | 2 | Lines 103–125 prescribe paired helper calls with controlled field changes; lines 73–84 give mount setup and scroll observations. |

Final label and reason: Good: Precise state transitions and negative cases support reliable implementation and testing. Score 10/10.
Selected for 10-spec pilot? Yes
Disagreement notes: 


## S13

Purpose: Restore the editor route and local board draft after refresh while locking edits during restoration.
Task type / scope: Fix / small frontend routing and draft-restoration feature. Editor URL encoding, refresh restoration, draft lock, landing-route clearing, back/forward navigation
Context needed: Existing local draft persistence is assumed; route literal and storage implementation remain design choices.
Initial impression (good/bad/mixed/uncertain) and reason: Good: Clear exclusions and observable refresh/navigation behavior, with limited restore-race test setup.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 2 | Lines 10–18 specify routing, local persistence, and restoration locking; lines 20–25 explicitly exclude backend storage, router migration, and export changes. |
| acceptance_criteria | 2 | Lines 29–38 define visible route, refresh, no-flash, restored-content, mutation-lock, and back/forward outcomes. |
| clarity_conciseness | 2 | Lines 5–6, 10–18, and 29–38 consistently distinguish retaining the editor view from restoring content, with concise boundaries. |
| references_constraints | 2 | Lines 10–17 identify the static URL and existing local persistence; lines 22–25 delimit backend, framework, and UI constraints. |
| verification_guidance | 1 | Lines 29–38 suggest manual refresh/navigation checks and line 39 names pnpm run ci, but no setup explains how to hold restore pending and verify the mutation lock or detect a transient landing flash. |

Final label and reason: Good: Clear behavior and scope; restoration-race verification needs a concrete setup. Score 9/10.
Selected for 10-spec pilot? No
Disagreement notes: 


## S14

Purpose: Document project-aware command resolution, overrides, and command families in a reference page.
Task type / scope: Documentation / one operations reference page. Create docs/reference/agents/operations/project-aware-operations.md from named implementation sources
Context needed: Page must be derived from overlay.py, catalog.py, and project-aware command initialization; required content is supplied here.
Initial impression (good/bad/mixed/uncertain) and reason: Good: Documentation task with explicit destination, sources, and required content.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 2 | Lines 5–13 specify the page path, resolution topics, command coverage, and authoritative implementation sources; lines 27–30 enumerate major command families. |
| acceptance_criteria | 2 | Lines 7–11 and 23–30 identify concrete content that can be checked for presence, including the precedence chain and override explanations. |
| clarity_conciseness | 2 | Lines 7–10 define project-aware behavior and give an ordered precedence chain; lines 27–30 replace a vague command reference with named families. |
| references_constraints | 2 | Lines 8–13 specify flags, environment variables, config location, implementation modules, and ProjectAwareLocalRoots. |
| verification_guidance | 2 | Lines 13 and 17–30 direct source-based review and inspection of the produced page for precedence, overrides, and command coverage. |

Final label and reason: Good: Bounded documentation deliverable with concrete content checks and implementation sources. Score 10/10.
Selected for 10-spec pilot? No
Disagreement notes: 


## S15

Purpose: Clean up sidebar install/upgrade icons and Create-Spec controls, labels, and responsive layout.
Task type / scope: UI fix and cleanup / sidebar title bar and Create-Spec webview. Distinct install glyph, title-bar menu groups, remove Load Template, turbo label, wrap at narrow widths
Context needed: VS Code menu groups, codicons, message names, CSS selectors, and known test exclusions are identified.
Initial impression (good/bad/mixed/uncertain) and reason: Good: Specific removal scope and practical source/UI checks; responsive breakpoint is imprecise.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 2 | Lines 9–15 specify icons, menu groups, complete control removal, unchanged option value, and wrap behavior; the intended change set is clear even though the width bound is open. |
| acceptance_criteria | 1 | Lines 19–23 provide exact icon, grouping, search, and label/build checks; line 24 uses 'narrow panel width' without a numerical test width. |
| clarity_conciseness | 2 | Lines 9–15 consistently distinguish glyph from color, visible label from option value, and removal from remaining artifacts. |
| references_constraints | 2 | Lines 10–15 and 28–31 identify menu contribution structure, message contracts, layout selectors, icon choices, and the existing option-title rendering path. |
| verification_guidance | 2 | Lines 19–24 prescribe package.json inspection, a specific repository-wide search, compile/test commands, and a resize observation. |

Final label and reason: Good: Actionable cleanup and checks; supported narrow-width range still needs definition. Score 9/10.
Selected for 10-spec pilot? No
Disagreement notes: 


## S16

Purpose: Encrypt enrolled face descriptors using Secret Service keys and preserve encryption during removal.
Task type / scope: Security feature / CLI enrollment, key rotation, and descriptor removal. AES-GCM key rotation on enroll, Secret Service failure handling, plaintext migration, encrypted remove flow
Context needed: Encrypted-store format and existing PAM helper contract are not supplied; atomic key/store update behavior needs clarification.
Initial impression (good/bad/mixed/uncertain) and reason: Mixed: Important success and failure cases are named, but safe rotation details are incomplete.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 1 | Lines 6–17 specify rotation, Secret Service failure, and migration; line 9 registers a new key before finishing the store update without defining recovery from a write/encryption failure. |
| acceptance_criteria | 1 | Lines 12–13 and 27–28 provide observable non-destructive error outcomes, but lines 9 and 17 give no pass/fail preservation rule for a failed store write after key registration. |
| clarity_conciseness | 2 | Lines 6–9 and 22–24 clearly distinguish rotating during enrollment from reusing the key during removal; prose is compact and consistent. |
| references_constraints | 1 | Lines 7–9 identify the service name, AES-256-GCM, and key length; lines 17 and 20 refer to an encrypted format and helper compatibility without defining that contract. |
| verification_guidance | 1 | Lines 6, 12–17, and 23–28 identify commands and failure cases, but do not give a fixture or inspection method for encryption, key compatibility, or failure atomicity. |

Final label and reason: Mixed: Clear security intent; persistence safety and reproducible validation need more detail. Score 6/10.
Selected for 10-spec pilot? No
Disagreement notes: 


## S17

Purpose: Surface existing activity-log usage as dashboard graphs for tool calls, response sizes, errors, latency, and timeline.
Task type / scope: Feature / usage aggregation backend and dashboard UI subsystem. Usage view switcher, aggregations over existing activity data, bytes-as-token proxy, tokens-saved headline; no new telemetry
Context needed: Existing activity API, model paths, and token-savings source are identified; performance/freshness bounds remain open.
Initial impression (good/bad/mixed/uncertain) and reason: Mixed: Substantial scenarios and integration detail, but key performance claims are unmeasured.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 2 | Lines 95–115 and 148–153 define v1 graphs, privacy, filtering, exclusions, and phase-2 token counting; the intended product scope is clear despite open freshness/percentile details. |
| acceptance_criteria | 1 | Lines 31–33, 62–63, and 77–78 give observable graph/filter results; lines 129–130 leave 'measurably delay,' 'fast bound,' and 'large activity log' without measurable limits. |
| clarity_conciseness | 1 | Lines 14 and 110 clearly distinguish bytes from tokens, but line 16 promises O(1) aggregation while percentile statistics (lines 105 and 109) are not reconciled with that cost claim. |
| references_constraints | 2 | Lines 137–146 identify ActivityRecord fields, the stats endpoint, Vue views, backend files, and token metrics; lines 98–101 specify local-data and concurrency constraints. |
| verification_guidance | 1 | Lines 27, 43, 58, and 73 suggest populated-log comparisons and UI actions, and line 115 names API tests/Playwright, but no benchmark workload or timing budget is supplied for the central performance requirement. |

Final label and reason: Mixed: Strong functional coverage and references; performance acceptance needs measurable bounds. Score 7/10.
Selected for 10-spec pilot? No
Disagreement notes: 


## S18

Purpose: Allow approved packages to contribute declarative EventWriter routing and catalog refresh contracts.
Task type / scope: Feature and architectural refactor / ingestion registry and catalog pipeline. Package processor contributions, persisted contracts, registry snapshots, subject ownership, Broadway ingestion, catalog refresh
Context needed: Existing package metadata, ownership policy, and platform-engine contracts are assumed; schema and conflict rules are not supplied.
Initial impression (good/bad/mixed/uncertain) and reason: Mixed: Explicit safety boundaries and failure behavior, but central contribution contracts remain abstract.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 1 | Lines 3–8, 31–54, and 81–96 define approval, persistence, and engine boundaries; lines 51–54 and 69–73 do not define the accepted contribution schema or route-conflict/ownership rules. |
| acceptance_criteria | 1 | Lines 18–22, 62–67, and 86–91 make inert, rejected, and retained-snapshot outcomes observable, but 'valid,' 'conflicts,' and 'bounded' lack criteria for constructing boundary cases. |
| clarity_conciseness | 2 | Lines 31–35 distinguish submitted contracts from runtime calls, and lines 81–84 distinguish declarative mappings from executable uploads. |
| references_constraints | 1 | Lines 33, 51–54, 94–96, and 119–121 identify CNPG, snapshot fields, Broadway, and artifact delivery constraints; no schema or reserved-namespace reference is provided. |
| verification_guidance | 1 | Lines 44–48 and 62–67 identify offline and invalid-refresh checks, but lack concrete valid/invalid package fixtures or subject-policy examples. |

Final label and reason: Mixed: Sound architectural intent; contract schemas and executable validation examples are needed. Score 6/10.
Selected for 10-spec pilot? No
Disagreement notes: 


## S19

Purpose: Increase unit-test coverage of the template domain to at least 80 percent.
Task type / scope: Testing / template-domain services, authorization, licensing, and resolvers. Listed .service/.authorization/.license/.resolver files under src/domain/template; entities/DTOs out of scope
Context needed: Target files and test stack are named; representative existing tests and a coverage command/configuration are not supplied.
Initial impression (good/bad/mixed/uncertain) and reason: Mixed: Explicit file inventory, but coverage measurement and required behavioral assertions are thin.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 1 | Lines 7–8 and 16–30 bound the file scope precisely, but lines 32–36 only suggest branch coverage and do not identify the material behaviors the new tests must assert. |
| acceptance_criteria | 1 | Line 4 provides an 80-percent target, but only the baseline (line 12) is explicitly statements; branch emphasis lacks a defined metric, denominator, or acceptance command. |
| clarity_conciseness | 1 | Lines 7–8 and 16–30 are concrete; the relationship between the general coverage target, statement baseline, and branch emphasis remains ambiguous. |
| references_constraints | 1 | Lines 33–35 identify Vitest 4.x, NestJS, and defaultMockerFactory, but do not point to a representative existing test or coverage configuration. |
| verification_guidance | 1 | Lines 32–36 offer a mocking approach and branch focus, but no test/coverage invocation, fixtures, or expected assertions explain how to validate the new suite. |

Final label and reason: Mixed: Useful work inventory; coverage contract and test expectations need specification. Score 5/10.
Selected for 10-spec pilot? Yes
Disagreement notes: 


## S20

Purpose: Classify thought_signature errors as model errors within the existing error-code system.
Task type / scope: Fix / small error-classification change within an existing classifier. classifyError mappings for timeout, turn limit, thought_signature variants, and unknown fallback
Context needed: Existing classifier is assumed; matching precedence for overlapping errors and several listed codes is not fully supplied.
Initial impression (good/bad/mixed/uncertain) and reason: Mixed: Concise examples for the new matches, but precedence and retry verification are incomplete.

| Dimension | Score | Evidence (lines/quote) and reason |
|---|---|---|
| requirements_scope | 1 | Lines 4 and 7–24 define signature, deadline, turn-limit, and fallback cases, but do not resolve an error that both wraps DeadlineExceeded and contains a signature string. |
| acceptance_criteria | 1 | Lines 7–24 specify exact returned enums for individual inputs; line 4 also promises prevention of learning-based retries without a corresponding retry assertion. |
| clarity_conciseness | 2 | Lines 14–20 explicitly separate snake_case and camelCase spellings, and lines 6–24 use consistent classifier input/output scenarios. |
| references_constraints | 1 | Line 4 supplies the six code mappings and lines 7–8 name wrapped-context handling, but no matching/precedence contract is given for ErrToolError, ErrIdleTimeout, or the retry gate. |
| verification_guidance | 2 | Lines 7–24 give directly constructible classifier inputs and expected enum assertions, including both signature spellings and an unknown-error control. |

Final label and reason: Mixed: Straightforward unit cases for the new strings; classification precedence and retry behavior need clarification. Score 7/10.
Selected for 10-spec pilot? No
Disagreement notes:
