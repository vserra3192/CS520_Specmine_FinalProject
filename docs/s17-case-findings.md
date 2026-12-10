# S17 case findings: dashboard delivery and eligibility

Checked December 10, 2026. **The dashboard UI reached `main` in PR #571 on June 2, 2026 at 07:06:47 UTC. A full delivery of the scored specification was not established. S17 is excluded from the full-scored-scope outcome analysis; its correction count is unmeasured, not zero.**

The starting lead was S17 in `results/pilot_audit/pr_path_evidence.csv`. [PR #553](https://github.com/smart-mcp-proxy/mcpproxy-go/pull/553) delivers request/response byte capture, a prerequisite for the graphs. Its merge is not the dashboard implementation anchor.

## Delivery to main

Public PR metadata identifies `main` as the base for all five deliveries. Each merge below is an ancestor of the pinned main revision `3e799e9dce0cd75d7f959ba1b80bde26fdb8814e` (committed December 10, 2026 at 07:40:38 UTC). Source changes were inspected; reported upstream test passes were not independently rerun.

| PR | Merged at (UTC) | Merge revision | Delivered scope |
|---|---|---|---|
| [553](https://github.com/smart-mcp-proxy/mcpproxy-go/pull/553) | June 1, 08:48:12 | `a5b5efce956128264380cb50dac46f3b0c61f940` | Byte capture on activity records. |
| [560](https://github.com/smart-mcp-proxy/mcpproxy-go/pull/560) | June 1, 14:22:10 | `bf710288e2e8862a1c9844e6f5a546e3ae5bfdde` | Actor-owned aggregate, persistence and cold-start rebuild. |
| [565](https://github.com/smart-mcp-proxy/mcpproxy-go/pull/565) | June 2, 02:42:32 | `33bb6e3950fda14191661e6da07e03db9bd3be12` | Usage API and cache, with explicit windowing/filtering limitations. |
| [570](https://github.com/smart-mcp-proxy/mcpproxy-go/pull/570) | June 2, 06:44:28 | `c2f1f9da490e90dcecff0746947e60e3912409b9` | Overview/Usage switcher, API client and initial inline panel. |
| [571](https://github.com/smart-mcp-proxy/mcpproxy-go/pull/571) | June 2, 07:06:47 | `37d203b6343e10bda25a84de149bd8a7911f2374` | Four chart components, Usage view, latency display, tokens-saved headline and lazy dashboard integration. |

PR #571's description says B1 had no committed work, but Git ancestry and PR #570's earlier merge establish that B1 had already reached main. The recorded sequence follows the Git objects and merge metadata.

## Pre-code specification and scored text

The [spec-only revision `390f0192`](https://github.com/smart-mcp-proxy/mcpproxy-go/blob/390f019236540235158aaa815a973947bf949858/specs/069-observability-usage-graphs/spec.md) was committed May 31 at 13:56:44 UTC. It adds only the specification and requirements checklist, and precedes the byte-capture implementation on the PR branch.

Its specification is byte-for-byte identical to [the scored S17 copy](../output/rubric_pilot/1a843dcb5c37/S17.md). No changed-text rescoring is required. This establishes text provenance, not independence of the existing ratings. Ratings were not changed in this audit.

## Why full delivery is not verified

The gaps are in requirements already present in the scored text; they are not the explicitly deferred Phase 2 token-estimation feature.

| Scored requirement | Observed implementation at PR #571 | Consequence |
|---|---|---|
| FR-001 and FR-004: per-tool statistics over the selected window, consistently across graphs; US4 scenario 2 and SC-006 | The API selects tools by their last-used timestamp and returns cumulative calls, bytes and latency. It does not recompute those metrics for 24h/7d. | A tool active inside the window can carry counts and bytes from outside it. A window selector alone does not fulfill the scored contract. |
| FR-008, US3 scenario 2 and SC-003: timeline reflects tool/server/status filters | Timeline buckets are global and trimmed by time only. Status filtering selects tool rows by membership rather than selecting matching events. | The timeline does not reflect only the requested matching calls. |

These limitations are explicit in the [immutable API contract](https://github.com/smart-mcp-proxy/mcpproxy-go/blob/37d203b6343e10bda25a84de149bd8a7911f2374/internal/contracts/types.go#L265-L277) and implemented in [the response builder](https://github.com/smart-mcp-proxy/mcpproxy-go/blob/37d203b6343e10bda25a84de149bd8a7911f2374/internal/httpapi/activity.go#L828-L943). PR #565 also states that exact per-tool windowed counts are deferred. The UI at this milestone exposes window/status/sort controls, without server/tool controls.

The ordinary aggregate path retains the cumulative metrics at the candidate 30-day cutoff and at [pinned current main](https://github.com/smart-mcp-proxy/mcpproxy-go/blob/3e799e9dce0cd75d7f959ba1b80bde26fdb8814e/internal/httpapi/activity.go#L1513-L1715). Later profile/client/token-scoped queries can rebuild window-bounded aggregates, but they do not make the normal unfiltered path satisfy the original requirement. The saved history and source checks do not establish a later full-scope integration date.

This is an exclusion from a full-scoped-specification comparison, not a claim that no dashboard was shipped. A narrower dashboard-UI study unit would need an explicit protocol decision and appropriate baseline scoring; it should not silently inherit the whole-spec score and a convenient outcome anchor.

## Follow-up disposition

A candidate UI-only interval would run **after June 2 at 07:06:47 UTC through July 2 at 07:06:47 UTC**, inclusive at the end. Its pinned main cutoff is `204b4bc54a488c571196a87807182d40b7004f45`. The scope gaps remain at that cutoff, so this interval is **not adopted as an eligible full-scope follow-up window**.

[PR #576](https://github.com/smart-mcp-proxy/mcpproxy-go/pull/576), merged June 3 at 02:04:11 UTC (`fa8efc50c2427225d5a3749c8c58b432b33f9cdf`), was inspected as a directly related integration repair. It moves the lazy gate inside the dashboard panel wrapper and changes test mounting so the async Usage component is exercised. The PR attributes the failures to B1/B2 integration and reports no user-facing behavior change. This does not by itself establish a correction attributable to specification quality; no outcome classification or count is assigned here.

No exhaustive post-delivery issue, PR, discussion or correction review was performed after the full-scope eligibility check failed. Both the confirmed-correction count and unresolved-event count remain `null`. Do not report zero corrections or reuse the June 1 byte-capture merge as the start date.

## Recorded evidence and reproduction

[Machine-readable findings](../results/pilot_audit/s17_case_findings.json) contain the full commit identifiers, baseline hash, merge metadata, changed paths, requirement findings, later path history, exclusion reason and follow-up disposition. Existing ratings and the original two-case implementation register are preserved.

Fetch the public `main` and `refs/pull/553/head` histories into a bare repository. For each delivery, check the public `/repos/smart-mcp-proxy/mcpproxy-go/pulls/<number>` record and verify its merge SHA with `git merge-base --is-ancestor <merge> <pinned-main>`. Inspect `git show <merge>` and compare `git show 390f019236540235158aaa815a973947bf949858:specs/069-observability-usage-graphs/spec.md` as raw bytes against the scored copy. Inspect `internal/httpapi/activity.go` at #571, the cutoff, and pinned main; the response builder's last-used filter, cumulative projection and global timeline are the decisive checks. No upstream build or application execution is needed for these provenance and source checks.
