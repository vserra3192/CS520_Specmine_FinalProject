# S02 follow-up: outcome review (Dec 10, 2026)

**Status: prepared with AI assistance (Grok Build); reviewed and signed off by Ayman on Dec 10, 2026. Classifications unchanged.**

Inputs: `s02_baseline_check.json`, `s02_path_review_queue.csv`, and the pinned public range `0dde06c1…bbf39fb0`. I fetched it into a bare repo and re-checked the 987-commit count. Decisions are in `s02_followup_review_ayman.csv`. I filled the blank `classification` and `reason` columns of the queue with the same decisions.

## What counts as a correction for S02

The S02 text (`output/rubric_pilot/1a843dcb5c37/S02.md`) requires three things:

1. A distinct `visible-output-stall-after-first-delta` classification once a first delta exists.
2. That classification must not depend on provider or model.
3. "Upstream pending" must stay separate from the visible stall until at least one assistant delta has arrived.

A is a later change that fixes behavior these requirements specified, or rewrites them because they were wrong. B is unrelated development. C is plausible but unproven.

## Window observable?

Yes. PR 418 integrated the feature into `main` on 2026-04-24T11:56:26Z. The 30-day window ends 2026-05-24T11:56:26Z at tip `bbf39fb0`. Local Git and GitHub agree on 987 reachable commits, 905 of them non-merge.

## How the window was covered

- **The 8 queued commits.** I read their diffs on the two diagnostic paths and their commit messages.
- **Spec-file screen.** I listed every commit in the window that touched `conversation-stream-latency-diagnostics` spec files. The living spec was edited by `f4cb97b` and re-synced by archive commits `9007e01`, `d4e783e` and `41cf2e8`. Diffing the living spec at PR 418 against the tip shows only one edit to existing text (`f4cb97b`: "Claude" → "Claude or Codex"). Everything else is added requirements. None of S02's three requirements was reversed.
- **Path and keyword screen.** I screened commit paths and subjects for latency, stall, diagnostics, first-token and visible. This found `823727f` and `5aa06c1`, which are also in the CSV.
- **Not done.** I did not read all 905 non-merge commits. I did not exhaustively search issues, PR comments or the Rust backend. Counts below are for this screen.

## Result

**Confirmed A: 0. Ambiguous events (C): 3. The correction count is not established as zero.**

| Event | Commits | Class | Why |
|---|---|---|---|
| E1: engine-scope widening | `f4cb97b` (May 4), `bb58e69` (May 4) | C | Stall classification was extended from Claude to Codex, then Gemini. `f4cb97b` edits the S02 scenario text. This is probably new scope driven by a Codex bug, but it did amend S02's own wording. |
| E2: backend root cause for the same symptom | `823727f` (Apr 27, PR #422) | C | A new change, `fix-claude-windows-streaming-latency`, says the Windows Claude stall is "no longer only" what the S02 change covers. It traces the stall to the backend forwarder, not the frontend render. S02's text is not contradicted. Commit `7e4649a` records that the backend fix resolved the symptom. This is the strongest candidate for A. |
| E3: upstream-pending false positive | `b7083eb` (May 24) | C | Stops "first-token pending" firing only because no assistant text has arrived while tool or command output is arriving. This narrows S02's rule "no delta → upstream pending", but the underlying rule partly predates S02. |

All other reviewed commits are B (`1b1a4c0f`, `c90f5183`, `e3873027`, `c552adb5`, `e4aadd8d`, `5aa06c1`).

## Judgment calls the team should confirm

- **E2.** If the team counts an incomplete fix of the same user-visible symptom as spec-attributable, E2 becomes A and the S02 count becomes 1. The evidence is the new proposal's own wording, not a statement that S02's spec was wrong.
- **E1 versus B.** If widening to new engines is treated as new feature scope, E1 becomes B.
- **Coverage.** If the team requires every commit in the window to be screened, mark the outcome unknown rather than reporting 3 ambiguous.

## Confounders

- The PRs are release bundles (#503 has 265 files). The commits are not individually attributable to a PR description, since the PR bodies are empty.
- Concurrent work in the window: Codex live-Markdown rendering, a realtime-performance change, Claude first-token tracing and thread-recovery fixes for issue #604.
- Commits 1 to 5 sit in PRs that merge into `chore/bump-version-0.4.13`. Commits 6 and 7 sit in `chore/bump-version-0.4.18`, and PR #560 merges that branch. Commit 8 is in `chore/bump-version-0.5.2`. I did not trace each version branch's merge into `main` individually.

## Reproduce

Follow `docs/reproducing-the-audit.md` (S02 section), then diff the living spec `openspec/specs/conversation-stream-latency-diagnostics/spec.md` between `0dde06c1` and `bbf39fb0`. Use `git show <sha> -- src/features/threads/utils/streamLatencyDiagnostics.ts` for each queued commit.
