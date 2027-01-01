# Software Factory — Agile Charter

Operating standard for **all** factories that pin this meta-factory. Product-specific cadence may be stricter; it must not be weaker on the items marked **required**.

## Sprint length (required)

- **~1 wall day** of planned execution (or one contiguous agent/user session window if shorter).
- Execution may span multiple calendar days. Measure the sprint by **planned vs actual execution time**, not by calendar span alone.
- Plan and commit stories **before** build starts.
- Call out **Expansion** vs **Consolidation** work explicitly in the plan.

## Roles

| Role | Who | Duty |
| --- | --- | --- |
| Product Owner | Human | Scope freeze, accept demos, prioritize short/mid/long improvements |
| Builder | Agent (+ human) | Execute committed stories; open PRs; keep gates green |
| Retro facilitator | User + Agent | Fill RETRO every sprint; promote portable lessons to harvest |

## Feedback and clarification (required)

- Always collect user feedback and course corrections, and integrate them into agent rules (`rj/sprint-close-requires-retro`).
- Always check work against `docs/` and user input before building. On conflict or ambiguity, stop and ask clarifying questions (`rj/docs-runbooks-freshness`).
- Before a sprint plan is committed, and again before a Story build starts, review the architecture and the EDDs the planned work depends on. If they disagree, stop and course-correct with the Product Owner (`rj/docs-runbooks-freshness`).

## Story points

- Estimate **at planning time** and record on the board/issue when the project supports a Story Points field.
- Prefer relative sizing consistent within the factory; trend across retros matters more than absolute calibration.

## Definition of Done (required)

A story is done only when:

1. Automated gates are green (lint/type/unit/e2e as the factory defines).
2. A PR is opened using the factory PR template (File-by-File + Critical Code Review).
3. Docs freshness is asserted for touched living docs (`docs/edd`, `docs/runbook`, `docs/agile` as applicable).
4. At the end of every Story, record a narrated demo of the running product that proves the PRD goals named on that Story, and commit the video under `docs/agile/demos/` (`rj/record-narrated-demos`). Finish Story remnants on that Story. Do not leave demo, docs, or issue close-out for sprint-end cleanup.
5. At the end of every Sprint, record the sprint demos with spoken narration of the demo goals before the retrospective.

## Mid-sprint scope

- Scope **freezes** at sprint start.
- New feedback becomes backlog unless it is a **defect against an acceptance criterion**.
- Swaps are one-for-one with Product Owner approval.
- Every mid-sprint addition is logged on the retro under **Unplanned scope** with **why**.

## Retrospective (required, every sprint)

A sprint is not closed, and the next sprint does not start, until this retro is filed in full. Merged stories do not close the sprint. A chat summary is not a retro.

**Pre-conditions**, before the retrospective meeting:

1. Review the GitHub Project. Confirm with the Product Owner that the sprint work is complete before close-out starts.
2. Close incidents where the work is done.
3. For incomplete work, decide whether it is still necessary to the sprint goal. Close won't-do items. If a shipped slice is done and leftover work is still necessary, close the shipped story, split the leftover into a new backlog issue, and leave that issue on the backlog.
4. Groom the backlog: close incidents that are no longer relevant, then prioritize and reorder remaining work for the next sprint.
5. Tag the stable release branch when the sprint shipped a stable slice. Record the tag in the retro. GitHub Releases are optional; the git tag is the mark.

Use [`templates/RETRO-sprint.md`](../templates/RETRO-sprint.md):

1. **Close-out record**, **stable release tag**, and **backlog grooming**.
2. **Achieved vs planned**, plus **production metrics** when they exist.
3. **Burndown** — story points remaining vs wall time (mermaid or generated chart).
4. **Unplanned scope** — what entered mid-sprint and **why**.
5. **≥3 went well** and **≥3 did not go well** from the agent; then prompt the user for the same.
6. Feed improvements into short / mid / long backlogs:
   - **Short** — 1–3 sprints
   - **Mid** — 3–11 sprints
   - **Long** — 11+ sprints
7. **Course corrections** — user feedback collected during the sprint and at the retro, and the agent rules that now carry it.

Product retros live in the **product repo** (`docs/agile/`). Name files so a sorted directory listing keeps each sprint plan beside its retro: `NNN-<id>-Sprint.md` and `NNN-<id>-Retro.md` (example: `001-RJ-Sprint.md`, `001-RJ-Retro.md`). Put the date window inside the file. Portable lessons are harvested into `www-softwareFactory/harvest/` and may become shared rules or tools.

## Templates

| Template | Use |
| --- | --- |
| [`templates/SPRINT-plan.md`](../templates/SPRINT-plan.md) | Commit stories + points before build |
| [`templates/RETRO-sprint.md`](../templates/RETRO-sprint.md) | Mandatory retro shape |
| Meta-factory improvement lists | [`agile/improvements/`](improvements/) |

## Success metrics (track on retros)

- Time-to-first-PR after sprint start (trend down).
- Unplanned-scope % of committed points.
- Rework/confusion items closed via short/mid/long backlog.
- % of factory repos on a declared rules pin within N sprints of a release.
