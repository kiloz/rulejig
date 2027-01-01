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

One sentence: what “done” looks like at end of day. Name the PRD scenarios or product goals this sprint will prove.

## Architecture and EDD review

Before this plan is committed, review the architecture and the EDDs the planned stories depend on (`rj/docs-runbooks-freshness`). Record alignment or the course correction here.

| Document | What the plan depends on | Aligned? | Course correction |
| :--- | :--- | :---: | :--- |
| `docs/edd/EDD-….md` | … | yes / no | … |

## Committed stories

| Issue | Story | Points | Expansion or Consolidation | PRD goals | DoD notes |
| :--- | :--- | :---: | :--- | :--- | :--- |
| #… | … | … | … | S… | gates / narrated demo / docs |

## Stakeholder demos

Record a narrated demo at the end of each Story and at the end of the Sprint. The spoken narration states the demo goals (`rj/record-narrated-demos`). Commit under `docs/agile/demos/`.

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
