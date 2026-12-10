# S05 follow-up — Ayman (Dec 10, 2026)

Independent re-check from `s05_baseline_check.json`, `s05_30day_result.json`, `s05_history_screen.csv`, `s05_window_changes.csv`, `s05_public_records.json`, and `s05_window_decisions.json` (did not use Victor's `s05_followup_review.csv`).

## Window observable?

Yes. PR 1001 merged `2026-06-09T16:45:49Z`; the 30-day public window ends `2026-07-09T16:45:49Z` with tip commit `e2ea58d3…`. Pre-code baseline `8ad033929…` matches the scored S05 text (`s05_baseline_check.json`).

## Screened mailing-path changes (9 commits)

All nine commits that touch `specs/035-*` or mailing package paths inside the window are class **B** (not a correction attributable to spec 035):

| Commit (short) | Subject gist | Classification |
|---|---|---|
| `8c24363c` | Feature 036 libs → `packages/` move | B — byte-identical provider blobs |
| `e22b63dc` | Mailing `tsconfig.build.json` for workspace build | B |
| `4f15022e` | Jest config during 036 migration | B |
| `a92f0410` | Renovate nodemailer v8 security bump | B |
| `88032667`, `f38ef18f` | Release version bookkeeping on mailing package | B |
| `9edcd490` | Repo-wide swc/jest (touches mailing jest config) | B |
| `a661f401` | Encounter notification bugfix (templates + `mailing.service.ts`) | B — spec 038 / PR 1057 scope |
| `711585c2` | i18n for encounter-change email actions | B — follows notification work |

**Confirmed spec-035 corrections (A):** 0. **Ambiguous (C):** 0.

Public-event coding in `s05_30day_result.json` agrees: `confirmed_public_corrections: 0`, `events.A` empty.

## Confounders

- Concurrent **feature 036** (Nx→Turborepo/pnpm) touches mailing only for moves, lockfiles, and build/test config.
- **Renovate/Dependabot** nodemailer upgrades (PR 736) are security maintenance, not spec-driven.
- **Spec 038 / encounter notifications** change `mailing.service.ts` and templates without altering provider transport requirements from 035.
- Provider transport blobs unchanged across the package move; spec file blob unchanged through window end.