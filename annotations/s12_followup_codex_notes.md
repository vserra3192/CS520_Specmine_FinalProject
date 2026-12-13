# S12 follow-up recheck · December 13, 2026

Codex repeated the history and public searches with the 10/10 score and earlier result visible. This is a separate technical check by the same agent. Human adjudication remains pending.

**Decision.** Retain B for all 43 commit and six discussion candidates in the [original register](s12_followup_codex.csv). The broader route check below adds no correction event. The observed totals remain **0 confirmed (A) and 0 ambiguous (C)**. An ambiguous event would require an observed change addressing the scored behavior with uncertain attribution. Sharing a component or input alone does not establish such a change.

## Delivery and window

On the pinned develop first-parent chain, proposal `2f83e723` preceded delivery `b66889aa`. The proposal, delivery parent, delivery archive and cutoff archive matched the [frozen text](../output/rubric_pilot/1a843dcb5c37/S12.md) by SHA-256. At delivery, SessionList used an initial mount flag and suppressed later selection switches. It queried both card layouts by session ID, skipped absent cards and used nearest-edge, auto scrolling. The helper tracked status, hidden state, directory and within-folder index. I inspected the component and helper test assertions without running the upstream suite.

The 30 days exclude May 3 at 22:54:54 UTC and include June 2 at 22:54:54 UTC. The last integration before the endpoint was `5ebd3cbe` at 21:42:26 UTC. Its successor `62353450` landed at 23:36:53 UTC. The range contains 386 commits including seven merges. A separate Git patch search found no edits to the scroll call, fingerprint, first-mount flag or card ID attributes in the list, card and helper during the range.

## Borderline decisions

| Evidence | Reason for B |
|---|---|
| PR 50, `0f32ca48` and its archive | The selected card gained a ring class. The living specification changed the visual indicator while retaining the four scrolling requirements. The PR, code and archive describe the same redesign. |
| `08564c23` | FlowArchitect changed log scrolling. SessionCard suppressed a prompt pulse for widget-bar prompts. Neither hunk corrected list positioning. |
| `d071436a`, `0c5735d1`, `4b09825b` | Workspace grouping, folder controls and drag handles changed. A collapsed workspace omits its children, consistent with skipping a missing card. No patch showed a correction to re-sort scrolling or a requirement to expand the workspace. |
| [PR 59](https://github.com/BlackBeltTechnology/pi-agent-dashboard/pull/59), `e75859e2`, surfaced outside the original keyword matches | The new helper preserves the ordinary session route and also derives a selected ID for the file-diff route. The documented defect was a landing page in place of FileDiffView. The change can supply a selection on another route, but no evidence describes a failed scroll with an existing selection. Count no separate event for its archive. |

## Reproduction and limits

Using the [documented commands](../docs/s12-followup-review.md#reproduce-or-review) with temporary output paths, the fresh public inventory and Git inventory matched both saved CSVs byte for byte. The public search covered 44 PRs, 16 issues and 87 comments. The comparison script reproduced the saved case CSV and statistics JSON byte for byte. Search results depend on mutable public records and last-update dates. The search cannot rule out private reports, unsearched review summaries or indirect regressions.
