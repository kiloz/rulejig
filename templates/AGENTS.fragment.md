# Software Factory — Shared Agent Fragment

> Paste or link this section into each product repo `AGENTS.md`.  
> Pin: see `VERSION` in `kiloz/www-softwareFactory`.  
> Stack-specific architecture (RLS, Next vs Python, etc.) stays in the **repo overlay**, not here.

## Branching, PR cadence & review

- Prefer one **stable releasable** default branch (name is repo-local: `production`, `main`, etc.). Cut short-lived `feat/*`, `fix/*`, `refactor/*` branches; merge via PR after CI passes.
- **Small, focused PRs:** separate **Expansion** (features) from **Consolidation** (refactor / simplify). Aim for 1–2 scoped issues per PR.
- **Pre-build alignment:** before schema, AuthZ/RLS, cross-service contracts, or security-sensitive changes, confirm design with the human first. Always check `docs/` against user input; on conflict or ambiguity, stop and ask clarifying questions. Before a sprint plan is committed, and again before a Story build starts, review the architecture and EDDs the planned work depends on (`rj/docs-runbooks-freshness.mdc`).
- **Mandatory PR body:** File-by-File Change Guide + Agent Critical Code Review (complexity, security, docs freshness, trade-offs). The guide columns are File, Change, and Review for. Do not put +/- line counts in that table (`rj/story-complete-pr-and-tests.mdc`). Use the shared template under `www-softwareFactory/templates/` (adapt checkboxes to the stack).

## Code quality & living docs

- Run **full automated gates before push**; do not push red. Fix and re-run.
- On story completion: gates green → push → **always open a PR** for human review (see `rj/story-complete-pr-and-tests.mdc`).
- **PR coverage:** product line coverage must be at least 74% before a PR is opened or updated. This is a PR gate, not a CI/CD or `main` gate (`rj/pr-coverage-floor.mdc`).
- **PR Test plan:** include host/IP/port, start recipe, auth, copy-paste commands, and pass criteria — not vague “smoke X” checkboxes (`rj/pr-test-plan-context.mdc`).
- **GitHub writes:** issues, PRs, checks, releases, and Project board updates use `gh`. Do not wait on MCP Submit forms (`kiloz/no-interactive-submit-forms.mdc`).
- **GitHub Projects:** refer to a Project by its title and URL, not by number alone (`rj/github-project-name-and-url.mdc`). Every Story, Task, and Bug has a parent (`rj/github-parent-issue.mdc`). A Story stays open while any child Task or Bug is open (`rj/story-open-while-children-open.mdc`).
- **Scope:** follow the asked change. Extra refactors, restyles, or “while we’re here” work wait for a yes (`kiloz/no-unprompted-deviation.mdc`). Keep existing comments (`rj/no-redact-comments.mdc`). Do not add agent authorship trailers (`kiloz/no-authorship-claims.mdc`).
- **Bug contract:** reproduce with evidence → root-cause → fix → regression test. Never disable checks, hide flakes with broader timeouts, or weaken AuthZ to go green (`rj/bug-reproduce-rootcause-regression.mdc`). On a bug, RCA, or CI failure, write a timeline and look earlier than the obvious red line (`rj/rca-timeline-before-fix.mdc`).
- **Docs SoT under `docs/`:** `edd/`, `runbook/` (mission filename + ToC; when/why + recipe + help in one file), `agile/`. No `docs/recipes/` or `docs/help/` trees. Assert freshness every PR (`rj/docs-runbooks-freshness.mdc`).
- **Local ops:** prefer a root task runner (`just` / Make / documented scripts). `just` with no arguments lists recipes. Long-running dev servers are **rc daemons**: start, stop, status, restart, and reset (`rj/dev-rc-daemons.mdc`, `rj/kill-dev-server-before-spawn.mdc`). A healthy start writes a lease (`tools/rc-lease/rc-lease`) and stop removes it. `dev` expires in 20 minutes. `queue` heartbeats only while a job is in progress, then releases. Reset drops the dev database volume and says what it keeps. `just test` / `just lint` stay in the foreground.
- **Large downloads:** files over 10 MB go through a resumable downloader (`hf download` for Hugging Face, `aria2c` or `curl -C - --retry-all-errors` otherwise), detached with a log, size-checked before rename (`rj/large-downloads-use-downloader.mdc`).
- **Local models:** igor llama-swap on `:18080` (`just swap-*`). Purpose ids: `code-json`, `story-draft`, `image-storyboard`, `image-consistent` (`kiloz/igor-llama-swap.mdc`). Narrow chores: `delegate_to_local_coder` for unread files under 12,000 characters; `just swap-ask code-json` in `computer` for a short prompt already in hand. Do not delegate a longer file — `search_docs` first. Board via `get_sprint_board`. Sprint status via `get_sprint_status` (`kiloz/mcp-tools.mdc`). Bypass only when the result is inaccurate, and only after an RCA in `www-softwareFactory/harvest/local-model/` (`kiloz/local-model-token-savers.mdc`).
- **Docker on igor:** name containers and images, reuse them, and `docker stop` test workers when the gate finishes (`kiloz/docker-named-reuse.mdc`). Postgres is `<repo>-postgres` with volume `<repo>-pgdata`.
- **Source of truth:** store owned artifacts at one canonical path; do not use home/repo symlink mirrors as entrypoints (`rj/source-of-truth-no-symlink-pointers.mdc`). Platform exceptions (init.d order, package shims) only.
- Committed env templates only (`.env.example`); real secrets never in git. Stow every secret in Infisical, in the repo-aligned project and the application folder (`kiloz/infisical-secrets.mdc`). GitHub, Vercel, and gitignored `.env` files are delivery copies.

## Agile (1-day sprint)

- Plan committed stories + points **before** build; call Expansion vs Consolidation.
- Sprints are planned as ~1 wall day. Execution may span multiple calendar days; measure planned vs actual execution time. Before the retro, confirm the sprint work is complete, then close the sprint on the board: review the GitHub Project, close done incidents, split leftover necessary work onto the backlog, and groom irrelevant items.
- Name sprint files `NNN-<id>-Sprint.md` and `NNN-<id>-Retro.md` so they sort beside each other. Put dates inside the files.
- Every sprint ends with a full retro using the meta-factory `templates/RETRO-sprint.md` shape (close-out, stable release tag, grooming, achieved vs planned, production metrics if any, burndown, unplanned why, agent ≥3 went well and ≥3 did not go well, then the user, short-mid-long, next plan). Tag the stable release branch as part of that retro. Always collect user feedback and course corrections and integrate them into agent rules. Do not close the sprint or start the next one until that document is filed (`rj/sprint-close-requires-retro.mdc`).
- At the end of every Story and every Sprint, record a narrated demo of the running product. The narration states the demo goals and the PRD goals the Story claims. Commit the video under `docs/agile/demos/` (`rj/record-narrated-demos.mdc`). Finish Story remnants on that Story instead of cleaning them up at sprint end (`rj/story-complete-pr-and-tests.mdc`).
- Mid-sprint scope freezes except defects / one-for-one swaps with Product Owner approval.

## Browser / device-code authentication

When a CLI needs the human to open a URL and enter a code (`gh auth login`, similar device flows): **prompt in chat immediately** with URL, code, what is being authorized, and why the agent cannot finish alone. Do not silent-wait on a terminal (`rj/prompt-user-browser-device-auth.mdc`).

## Playwright / UI E2E (when applicable)

Prefer `data-testid` / `getByTestId` over brittle CSS or DOM structure unless the human grants an exception (`rj/e2e-prefer-data-testid.mdc`). Playwright and Lighthouse gates run against a production build, not `next dev` (`kiloz/ui-gates-on-production-build.mdc`).
