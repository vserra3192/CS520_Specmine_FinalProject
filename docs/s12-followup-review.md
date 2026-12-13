# S12 follow-up review: selected session card auto-scroll

**Finding.** The exact specification scored 10/10 preceded delivery on `develop`. During the next 30 days the public screen identified **0 confirmed specification-related corrections (A)** and **0 ambiguous events (C)**. Codex conducted the baseline and outcome review on December 13, 2026, with access to the score and the earlier quick screen. Victor and Ayman supplied the original quality ratings. Neither has signed off on this outcome. The earlier quick screen and this expanded review are successive reviews by the same agent.

## What shipped and when

The [proposal](https://github.com/BlackBeltTechnology/pi-agent-dashboard/commit/2f83e72303299e67e11093ab1a7fab552cec0988) entered the first-parent history on May 3 at 21:59:17 UTC. It changed five proposal files. The proposal text, the file in the immediate parent of delivery, and the archived spec at delivery and window end matched the frozen reading copy byte for byte. Its SHA-256 is recorded in the [baseline record](../annotations/s12_baseline.json). The helper and its tests were introduced with the subsequent [implementation](https://github.com/BlackBeltTechnology/pi-agent-dashboard/commit/b66889aaa8e11ca528f2779e6c91c78eb63f8eaf). Both the proposal and implementation lie directly on the pinned branch's first-parent chain.

| Scored requirement | Evidence in the delivery commit |
|---|---|
| Scroll after a background re-sort of the selected session | The list tracks the selection and its position fingerprint. A changed selection skips the scroll. A missing card yields no scroll. A present card uses instant, nearest-edge scrolling. |
| Scroll once on arrival at a session deep link | The first-mount ref permits an initial scroll when a selected card is present. The component test covers initial selection, no selection and subsequent selection changes. |
| Detect position-affecting changes | The helper tracks status, hidden state, working directory and index within the folder. Its tests exercise all four and check that unrelated fields leave the fingerprint stable. |
| Locate the selected card in the rendered list | The desktop and mobile card roots expose the session ID. The list queries within its own container. |

The upstream task record reports passing unit/component checks and manual browser checks. We inspected the historical code and test assertions. We did not independently execute that upstream test suite. The integration establishes public branch delivery, not a production deployment time.

## Follow-up evidence

The window is open at May 3, 22:54:54 UTC and closed at June 2, 22:54:54 UTC. We located the last first-parent revision by the cutoff, then took the integration-to-cutoff Git range. It contains **386 newly reachable commits**, including seven merges. We screened each full commit message, changed filenames and added/deleted patch lines across the repository. Merge diffs use the first parent, so integration can repeat earlier work. We also checked the original source files, helper, tests and spec paths directly regardless of keywords. The [commit inventory](../results/pilot_reviews/s12_history_screen.csv) identifies 43 candidate commits, including all 26 that touched the designated feature paths.

We queried GitHub for items created, closed, merged or last updated around the window, then applied the exact UTC bounds and removed duplicates. This returned **44 PRs (37 merged) and 16 issues**. We screened their titles and bodies plus **60 issue-thread comments and 27 inline PR comments** created inside the window. Six items matched the discussion terms. None of those comments matched. The [public-record inventory](../results/pilot_reviews/s12_public_screen.csv) preserves the URLs, dates and terms. GitHub search and edited body text can change after the fact. A historical update can be missed when the current last-update date is later. Private discussions and unmentioned indirect regressions remain unobservable.

The [coding register](../annotations/s12_followup_codex.csv) gives a reason for every candidate. A requires evidence that ambiguous, omitted or misunderstood specification content contributed to a later correction. B covers unrelated work, maintenance and intentional expansion. C preserves plausible but unresolved attribution. All 43 commit candidates and six discussion candidates were coded B. A PR, its merge and the later archive can represent one change. No A or C event survived for deduplication.

| Candidate | Coding decision |
|---|---|
| [PR 50, selected-card redesign](https://github.com/BlackBeltTechnology/pi-agent-dashboard/pull/50) and its spec archive | B. The new requirement added an animated ring to distinguish the selected card. The four scored scrolling sections of the living spec carried through the window unchanged. |
| [Flows plugin scrolling fix](https://github.com/BlackBeltTechnology/pi-agent-dashboard/commit/08564c237ba949ba84824c140325c594a0a5e712) | B. The scroll-related patch changes a plugin log. The card hunk changes a prompt indicator. Neither addresses the selected card moving after a session re-sort. |
| [Folder workspaces](https://github.com/BlackBeltTechnology/pi-agent-dashboard/commit/d071436a058be37120fab2b7951d5a6264ad159b) | B. New workspace containers changed how folders were displayed. The patch leaves the selected-card scroll effect in place and describes a new grouping feature. |

The [separate Codex recheck](../annotations/s12_followup_codex_notes.md) reproduced both inventories and retained the original decisions. It also examined PR 59, which changed selection on the file-diff route. Human adjudication remains pending.

## Reproduce or review

Run the following from the project root with its Python environment. Use an upstream clone with history through the pinned December revision. The snapshot CSVs and coding register can be inspected offline.

~~~sh
git clone --bare https://github.com/BlackBeltTechnology/pi-agent-dashboard.git /tmp/s12-dashboard.git
git -C /tmp/s12-dashboard.git log --first-parent --format='%H %cI' d576f80271b40fc1b78fd68197b0e2f33018eab9
git -C /tmp/s12-dashboard.git rev-list -1 --first-parent --before=2026-06-02T22:54:55Z d576f80271b40fc1b78fd68197b0e2f33018eab9
.venv/bin/python scripts/s12_window.py /tmp/s12-dashboard.git /tmp/s12-history.csv --public-cache /tmp/s12-public --public-output /tmp/s12-public.csv --fetch-public
.venv/bin/python scripts/compare_pilot_reviews.py
~~~

The cutoff command returns `5ebd3cbe78ddad669250f9df7615f3f1e2f3eaf3`. The screen command verifies the four baseline copies and rebuilds the two search inventories. The comparison script validates decision coverage, counts distinct A and C events and joins the result to the frozen five-dimension profile. A team reviewer can record any disagreements with the commit or discussion URL, classification and reason. Preserve the original Codex register as the record of this review.
