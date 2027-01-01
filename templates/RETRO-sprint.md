# NNN-\<id\>-Retro — Sprint N Retrospective & Next Sprint Plan

A sprint is planned as about **1 wall day**. Execution may span multiple calendar days. Measure **planned vs actual execution time**. Close the sprint on the board **before** the retrospective meeting. Then write this document. A chat summary is not a retro. The sprint stays open, and the next sprint does not start, until this file is filed in the product repo (`rj/sprint-close-requires-retro`).

Copy this file to `docs/agile/NNN-<id>-Retro.md` beside `NNN-<id>-Sprint.md` (or that repo's recorded overlay path). Keep the date window in the metadata table, not in the filename. Fill every section. Leave User rows as `_awaiting feedback_` until the Product Owner answers.

| Metadata Field | Value |
| :--- | :--- |
| **Document ID** | `NNN-<id>-Retro` |
| **Sprint** | Sprint N — \<title\> |
| **Sprint Window** | \<start⟩ → ⟨end⟩ (planned ~1 wall day; record actual execution time) |
| **Planned execution** | \<hours or session\> |
| **Actual execution** | \<hours or session\> |
| **Date** | YYYY-MM-DD |
| **Participants** | User (Product Owner) + AI Coding Agent |
| **Project** | \<Project name\> \<URL\> |
| **Factory rules pin** | vX.Y.Z (`kiloz/<authoring-repo>`) |
| **Status** | Draft / Proposed / Accepted |

---

## Pre-conditions (required before the retrospective)

Do this close-out first. Record the result in section 0. Do not start section 3 until the board matches reality.

Before P1, confirm that the sprint work is complete. If sprint stories, tasks, bugs, or PRs are still open, show them to the Product Owner with links and wait for confirmation before starting close-out.

### P1. Review the GitHub Project

1. Name the Project and give its URL (`rj/github-project-name-and-url`).
2. Read the board (`get_sprint_status`, `get_sprint_board`, or `gh project item-list`).
3. List every committed sprint story, plus Tasks and Bugs that moved during the sprint.
4. Compare each item to merged PRs, acceptance criteria, and the live product.

### P2. Close incidents where the work is done

Close a Story, Task, or Bug only when its acceptance criteria are met and every child Task or Bug is closed (`rj/story-open-while-children-open`). A merged PR is evidence, not automatic close.

1. Comment the evidence (PR, gate, demo). A functionality demo is the committed narrated video under `docs/agile/demos/` (`rj/record-narrated-demos`).
2. Close the issue.
3. Set Project Status to Done.

### P3. Decide incomplete work against the sprint goal

For each open committed item, ask: is the leftover work still necessary to achieve the goal this sprint set out to accomplish?

| Decision | Action |
| --- | --- |
| Leftover work is **no longer necessary** | Close the incident as not planned. Comment why the sprint goal no longer needs it. |
| The story **shipped the achieved slice**, and leftover work **is still necessary** | Close the shipped story. Open a new Story (or Task) for the incomplete items only. Put that new issue on the backlog (Todo), with parent set (`rj/github-parent-issue`). |
| **Nothing shippable** landed, and the work is still necessary | Leave the original issue open. Move it to the backlog (Todo). Do not pretend it closed. |
| Work is still necessary and belongs in the **next** sprint | After grooming, it may be committed on the next plan. It does not stay silently In Progress across the retro. |

### P4. Do not skip this close-out

- Do not start the next sprint build while committed stories from this sprint are still open without a recorded P3 decision.
- Do not close a Story while a child Task or Bug is open.
- Do not close the sprint tracking issue until this retro is Accepted.

### P5. Tag the stable release branch

A retrospective marks the sprint's stable slice with a git tag on the release branch. GitHub Releases are optional. The tag is the mark.

1. Name the stable branch: the repo `origin/HEAD` default, or the recorded release branch (`main`, `production`, `staging-demo`, and similar).
2. If the sprint shipped a stable slice, create an annotated tag on that branch tip and push it to origin. Do not move an existing tag.
3. Factory authoring repo: after a `VERSION` merge, `just release-tag` then `just release-tag-push`.
4. Product repos: tag `vX.Y.Z` for the product version that this sprint declared stable.
5. If nothing stable shipped, record `N/A` and why.

Record the result in section 0. A retro is incomplete while a shipped stable slice has no tag, or while the tag row is empty.

---

## 0. Sprint close-out record

Fill this from the pre-conditions.

| Issue | Board before | Work done? | Decision | Board after | Evidence |
| :--- | :--- | :--- | :--- | :--- | :--- |
| #… | Todo / In Progress / Done | yes / partial / no | close done / close won't-do / split leftover / keep on backlog | … | PR / AC / comment |

**Sprint goal:** \<one sentence from the plan\>

**Goal met?** yes / partial / no — \<why\>

### Stable release tag

| Branch | Tag | Commit | Pushed to origin? | Notes |
| :--- | :--- | :--- | :---: | :--- |
| \<origin default or release branch\> | `vX.Y.Z` or `N/A` | \<sha\> | yes / no / N/A | shipped stable slice / nothing stable shipped |

---

## Backlog grooming (required before next-sprint commit)

After close-out, groom the backlog. Record the result here. Do not commit the next sprint until this table is filled.

| Issue | Why it was on the board | Still relevant? | Action | New priority / order |
| :--- | :--- | :---: | :--- | :--- |
| #… | … | Y/N | close / keep / split / rewrite / parent / defer | next sprint / later / drop |

Grooming rules:

1. Close incidents that are no longer relevant (duplicates, superseded stories, work the product no longer needs).
2. Reorder remaining work to the next sprint's priorities.
3. Every remaining Story, Task, and Bug has a parent.
4. Next-sprint candidates are Todo, not leftover In Progress from a closed day.

---

## 1. Sprint at a Glance

- **Window:** planned ~1 wall day. Record calendar start and end, plus planned vs actual execution time.
- **Committed:** N stories, **P story points**.
- **Delivered:** **Q story points** (committed work that closed as done).
- **Achieved vs planned:** what the sprint goal asked for, and what actually shipped.
- **Unplanned growth:** R points (R/P %).
- **Mode callout:** Expansion / Consolidation / Mix.

### 1.1 Achieved vs planned

| Goal / story | Planned | Achieved | Gap |
| :--- | :--- | :--- | :--- |
| Sprint goal | … | … | … |
| #… | … | … | … |

### 1.2 Production metrics (if we have them)

Use live production or the closest production-like gate. If none exist, write `N/A` and why.

| Metric | Source | Value | Notes |
| :--- | :--- | :--- | :--- |
| … | production / CI / local prod build | … | … |

---

## 2. Burndown: Story Points Remaining vs Wall Time

### 2.1 Estimation method

- Points estimated at **planning** (preferred) or retroactively labeled as estimates.
- Time axis = wall clock from sprint open → last merge / session end.

### 2.2 Committed stories

| Issue | Story | PR | Points | Closed |
| :--- | :--- | :---: | :---: | :--- |
| #… | … | #… | … | … |

### 2.3 Scope added mid-sprint (required)

| Time | What entered | Why | Points | Attached to |
| :---: | :--- | :--- | :---: | :--- |
| … | … | defect / swap / PO exception / other | … | … |

### 2.4 Burndown data

Points remaining = total scope − points done. Ideal = linear from committed points at start to 0 at end.

| Time | Event | Scope | Done | Remaining | Ideal |
| :---: | :--- | :---: | :---: | :---: | :---: |
| start | Sprint opened | P | 0 | P | P |
| … | … | … | … | … | … |
| end | Sprint closed | … | … | 0 | 0 |

```mermaid
xychart-beta
    title "Sprint burndown: remaining (first) vs ideal (second)"
    x-axis ["t0", "t1", "tend"]
    y-axis "Story points remaining" 0 --> 40
    line [P, ..., 0]
    line [P, ..., 0]
```

Or generate with: `tools/factory-retro-burndown events.csv`

---

## 3. What Went Well (≥3 required from the agent, then ≥3 from the user)

### 3.1 Agent

The agent writes at least three items before prompting the user.

1. …
2. …
3. …

### 3.2 User

Prompt the Product Owner. Do not invent these items.

1. _awaiting feedback_
2. _awaiting feedback_
3. _awaiting feedback_

---

## 4. What Did Not Go Well (≥3 required from the agent, then ≥3 from the user)

Each agent item names the problem, root cause, action, owner, and horizon.

### 4.1 Agent

| # | Problem | Root cause | Action (owner) | Horizon |
| :---: | :--- | :--- | :--- | :--- |
| 1 | … | … | … | Short / Mid / Long |
| 2 | … | … | … | … |
| 3 | … | … | … | … |

### 4.2 User

Prompt the Product Owner. Do not invent these items.

| # | Problem | Root cause | Action (owner) | Horizon |
| :---: | :--- | :--- | :--- | :--- |
| 1 | _awaiting feedback_ | | | |
| 2 | _awaiting feedback_ | | | |
| 3 | _awaiting feedback_ | | | |

---

## 5. Improvement backlog updates

Copy accepted actions into the factory's short/mid/long lists (product `docs/agile/` and, when portable, propose harvest → `www-softwareFactory/agile/improvements/` + `harvest/LEDGER.md`).

| Horizon | Items added this retro |
| --- | --- |
| Short (1–3) | … |
| Mid (3–11) | … |
| Long (11+) | … |

### 5.1 Course corrections and agent rules

List the user feedback and course corrections collected during the sprint and in this retro. Integrate each one about agent behavior into an agent rule, or say why no rule is needed.

| Feedback or course correction | When given | Agent rule added or updated | Status |
| :--- | :--- | :--- | :--- |
| … | during sprint / retro | overlay path, shared rule id, or `none` and why | done / harvest candidate / N/A |

---

## 6. Next sprint plan (sketch)

- Committed stories + points (link to full [`SPRINT-plan`](SPRINT-plan.md) when used).
- Expansion vs Consolidation callout.
- Pin bump? yes/no — target version.
- Confirm grooming in the Backlog grooming section is done.

---

## 7. Portable harvest candidates

| Symptom (confusion / rework / bug) | Candidate rule or tool | Promote now? |
| :--- | :--- | :---: |
| … | … | Y/N |
