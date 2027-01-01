# NNN-\<id\>-Sprint — Plan (commit before build)

Copy this file to `docs/agile/NNN-<id>-Sprint.md` so it sorts beside `NNN-<id>-Retro.md`.

| Metadata Field | Value |
| :--- | :--- |
| **Sprint** | Sprint N — \<title\> |
| **Window** | ~1 wall day / session: \<start⟩ → ⟨target end⟩. Execution may span multiple calendar days; record planned vs actual execution time in the retro. |
| **Mode** | Expansion / Consolidation / Mix |
| **Factory rules pin** | vX.Y.Z |
| **Status** | Committed |

## Goal

One sentence: what “done” looks like at end of day.

## Committed stories

| Issue | Story | Points | Expansion or Consolidation | DoD notes |
| :--- | :--- | :---: | :--- | :--- |
| #… | … | … | … | gates / demo / docs |

## Stakeholder demos

Record each demo as a narrated video of the running product (`rj/record-narrated-demos`). Commit under `docs/agile/demos/`.

### 1. \<demo title\>

1. …
Pass: …

**Total committed points:** P

## Out of scope (explicit)

- …

## Risks / pre-build alignment needed

- …

## Ops

- Task runner entrypoint (e.g. `just …`).
- Kill stale servers before spawn.
- Wake host via `ssh igor-dev` if remote.
