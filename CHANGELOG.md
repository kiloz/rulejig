# www-softwareFactory changelog

## Unreleased

## 0.4.20 — 2027-01-01

- `rj/record-narrated-demos`: drive the recording at human-visible speed. Move a visible pointer to the control being used, and type at human speed.
- Private-rule sync: a granted private repo pulls public `rj/` from the git mirror and private rules from `GET /api/private-sync`. GitHub Actions OIDC is the preferred proof. A hashed per-repo token is the fallback. Public repos are refused. Public and private checksums live in `rules-SHA256` and `private-SHA256`. Public sync leaves existing private namespaces in place. Apply `008_repo_grants.sql` before hosted grants.
- Consumer action: after `v0.4.20` is tagged and published, re-sync so the pin is `0.4.20`. Existing consumers that select `host/igor` stay on `0.4.8` with `factory-sync` disabled. `1.0.0` still waits until every current EDD is fully executed.

## 0.4.19 — 2027-01-01

- `rj/record-narrated-demos`: record a narrated demo at the end of every Story and every Sprint. The spoken narration states the demo goals and the PRD goals the Story claims. On igor the voice stays Kokoro-82M.
- `rj/story-complete-pr-and-tests`: Story definition of done is tied to those PRD goals. Finish demo, docs, and issue remnants on the Story instead of cleaning them up at sprint end.
- `rj/docs-runbooks-freshness`: before a sprint plan is committed, and again before a Story build starts, review the architecture and the EDDs the planned work depends on. Stop and course-correct with the Product Owner when they disagree.
- `v0.4.16` and `v0.4.18` are tagged on the authoring repo and published to `kiloz/rulejig`.
- Consumer action: after `v0.4.19` is tagged and published, re-sync so the pin is `0.4.19`. Existing consumers that select `host/igor` stay on `0.4.8` with `factory-sync` disabled. `1.0.0` still waits until every current EDD is fully executed.

## 0.4.18 — 2027-01-01

- Add `rj/record-narrated-demos`. When asked to demonstrate functionality, or when a sprint plan names stakeholder demos, record the running product with spoken narration and commit the video under `docs/agile/demos/`. Recipe: `just demo-speak` (Kokoro-82M on igor), `just demo-mux`, [RunBook_RecordNarratedDemos](docs/runbook/RunBook_RecordNarratedDemos.md).
- Add `tools/factory-prune-local-branches` and `just prune-branches`. The noon Pacific cron deletes merged `~/_src` branches from the local checkout and from origin after asserting the tip is on `origin/<default>` and every location has that work committed. Output is a table of repo, action, branch, location, protected, and reason. Location is `local`, `remote`, or `local+remote`. Protected branches are identified without GitHub branch protection: names that contain `main` / `master` / `prod` / `demo` / `staging-demo` / `staging`, named long-lived branches `develop` / `GoGlobbie.com` / `factory-baseline`, each repo's origin default, and any branch whose tip is a release tag. Dry-run lists every local and origin branch as keep or would-delete and changes nothing. Current branches, protected branches, unpushed commits, and unmerged work stay.
- Consumer action: after `v0.4.18` is tagged and published, re-sync so the pin is `0.4.18`. Existing consumers that select `host/igor` stay on `0.4.8` with `factory-sync` disabled. `1.0.0` still waits until every current EDD is fully executed.

## 0.4.17 — 2026-12-30

- The sync and check actions refuse the private authoring repo, source URLs with credentials, and any source that carries private rules. Every consumer reads public releases with no credential.
- The sync action opens a PR for repos that have no `.factory` folder, which covers every first adoption and every upgrade after 0.4.7. The PR now includes process-pack files outside `.rulejig/`, and `.rulejig/rules-SOURCE` records the source URL instead of a temporary path.
- `/builder` offers and counts only the rules in the public release, so `host/igor` is gone. `/start` and `/builder` read the same pin, and tests sync their generated files unchanged.
- Consumer action: new consumers copy the files from `/start`. Existing consumers that select `host/igor` stay on `0.4.8` with `factory-sync` disabled. Other consumers move their check and sync workflows to the exact tag `v0.4.17`. `1.0.0` still waits until every current EDD is fully executed.

## 0.4.16 — 2026-12-30

- `rj/sprint-close-requires-retro` and `templates/RETRO-sprint.md`: always collect user feedback and course corrections, and integrate them into agent rules. The retro template adds section 5.1 for those corrections. Before close-out, confirm with the user that the sprint work is complete.
- `rj/docs-runbooks-freshness`: always check work against `docs/` and user input before building. On conflict or ambiguity, stop and ask clarifying questions, then record the answer in the matching doc.
- `agile/CHARTER.md` and `templates/AGENTS.fragment.md` carry both requirements.
- Consumer action: after `v0.4.16` is tagged and published, re-sync so the pin is `0.4.16`. Keep check and sync workflows on the exact tag `v0.4.16`. `1.0.0` still waits until every current EDD is fully executed.

## 0.4.15 — 2026-12-25

- Retrospectives tag the stable release branch. `templates/RETRO-sprint.md` and `rj/sprint-close-requires-retro` require an annotated git tag on the release-branch tip when the sprint shipped a stable slice, or `N/A` and why. Factory authoring still uses `just release-tag` and `just release-tag-push` after a `VERSION` merge. GitHub Releases stay optional. The git tag is the mark.
- Consumer action: after `v0.4.15` is tagged and published, re-sync so the pin is `0.4.15`. Keep check and sync workflows on the exact tag `v0.4.15`. `1.0.0` still waits until every current EDD is fully executed.

## 0.4.14 — 2026-12-24

- `/start` and the config builder offer optional process packs `templates`, `agile`, `issue_templates`, and `license`. Default stays off: generated `.rulejig/config.yml` has no `process:` key until a pack is selected. `license` stays unchecked until the consumer wants the RuleJig `LICENSE` bytes. Core-only rule sync and rule-pack selection stay unchanged.
- Consumer action: after `v0.4.14` is tagged and published, re-sync so the pin is `0.4.14`. Keep check and sync workflows on the exact tag `v0.4.14`. Add `process:` only if the repo wants those packs. Select `license` only if the repo wants the RuleJig `LICENSE` bytes. `1.0.0` still waits until every current EDD is fully executed.

## 0.4.13 — 2026-12-24

- The public mirror README now shows how to clone a tag, run `factory-rules-sync` and `factory-rules-check`, and call `kiloz/rulejig/.github/actions/check` at the exact 0.x tag.
- Check still accepts leftover `.factory/` metadata until 1.0.0. `/start` still uses the exact 0.x Action tag.
- `1.0.0` is not cut in this release. It waits until every current EDD is fully executed.
- Consumer action: after `v0.4.13` is tagged and published, re-sync so the pin is `0.4.13`. Keep check and sync workflows on the exact tag `v0.4.13`.

## 0.4.12 — 2026-12-24

- Optional process-pack sync: `factory-rules-sync` and `factory-rules-check` read `process:` from `.rulejig/config.yml`. Named packs are `templates`, `agile`, `issue_templates`, and `license`, from the frozen list in `process/packs.yml`. With no `process:` keys, sync stays rules-only. `templates` and `agile` copy under `.rulejig/process/`. `issue_templates` copy into `.github/ISSUE_TEMPLATE/` and leave extra local templates in place. `license` copies `LICENSE` only when selected; an unselected consumer `LICENSE` is not drift. An unknown `process` key fails sync and check, names the key, and changes nothing. Pins older than 0.4.12 ignore `process:` keys. Selected files are recorded in `.rulejig/process-SHA256`. Offline check fails and names `DRIFT` when a managed process file differs. The public mirror allowlist now packs `templates/`, `agile/CHARTER.md` and `agile/improvements/`, `.github/ISSUE_TEMPLATE/`, `process/packs.yml`, and `LICENSE`. `/start` and the config builder do not offer process packs in this release.
- Consumer action: after `v0.4.12` is tagged and published, re-sync so the tools accept `process:`. Add `process:` only if the repo wants those packs. Select `license` only if the repo wants the RuleJig `LICENSE` bytes. A repo that leaves `process:` unset keeps today's rule-only sync.

## 0.4.11 — 2026-12-24

- Update private `kiloz/mcp-tools`: sprint-status requests use `get_sprint_status` or `just sprint-status`. The report lists live board facts, open PRs, release tags, and recently closed issues, then a **Needs a human** section. Keep/drop, cross-repo blockers, and review order stay with a human.
- Consumer action: after `v0.4.11` is tagged, re-sync with `--source` pointing at the authoring checkout so `.cursor/rules/kiloz/mcp-tools.mdc` names `get_sprint_status`. The public mirror does not pack `kiloz/` rules.

## 0.4.10 — 2026-12-24

- Add private `kiloz/infisical-secrets` to `sdlc/standard`: every secret is stowed in Infisical, in the repo-aligned project and the application folder. GitHub Actions, Vercel, and gitignored `.env` files are delivery copies. The public mirror does not pack `kiloz/` rules.
- Consumer action: after `v0.4.10` is tagged, re-sync with `--source` pointing at the authoring checkout so `.cursor/rules/kiloz/infisical-secrets.mdc` is present.

## 0.4.9 — 2026-12-24

- Retrospective template now requires sprint close-out and backlog grooming before the meeting. Sprints stay planned as ~1 wall day; execution may span multiple calendar days and is measured by planned vs actual execution time. Sprint and retro files use `NNN-<id>-Sprint.md` and `NNN-<id>-Retro.md` so a sorted listing keeps each plan beside its retro. Dates stay inside the file. The retro records achieved vs planned, production metrics when they exist, and at least three went-well and three did-not-go-well items from the agent, then the same from the user.
- `rj/sprint-close-requires-retro` and `rj/docs-runbooks-freshness` name the new retro path. Recorded overlays that still use `docs/agile/RETRO-*.md` stay valid.
- Plan and PRD feature F-B10: RuleJig may optionally manage and sync templates, agile process files, GitHub issue templates, and licenses. Implementation is [story #81](https://github.com/kiloz/rulejig-private/issues/81). Default remains rule-only sync.
- Consumer action: after `v0.4.9` is tagged, re-sync so `.cursor/rules/rj/sprint-close-requires-retro.mdc` and `docs-runbooks-freshness.mdc` name `NNN-<id>-Retro.md`. Name new sprint and retro files with that pattern. Existing `RETRO-*.md` files may stay until the product repo records the new overlay.

## 0.4.8 — 2026-12-22

- Add private `kiloz/docker-named-reuse` to `host/igor`: name containers and images, reuse them, and `docker stop` test workers when the gate finishes. Postgres stays `<repo>-postgres` / `<repo>-pgdata` (EDD-IgorDevFactoryHost §5.2, FACT D5).
- Consumer action: after `v0.4.8` is tagged, re-sync with `--source` pointing at the authoring checkout so `.cursor/rules/kiloz/docker-named-reuse.mdc` is present. The public mirror does not pack `kiloz/` rules.

## 0.4.7 — 2026-12-22

- Sync writes `rules-VERSION`, `rules-SOURCE`, and `rules-SHA256` under `.rulejig/` and removes leftover `.factory/rules-*` files. Overlays and unrelated files stay.
- Check, offline check, satellites, and the consumer Actions read `.rulejig/` first and still accept `.factory/` during the migration window. That window closes at 1.0.0.
- Consumer action: after `v0.4.7` is tagged and published, re-sync and commit `.rulejig/rules-*`. Delete leftover `.factory/rules-*` if the sync PR did not already remove them.

## 0.4.6 — 2026-12-22

- `factory-rules-sync` and `factory-rules-check` resolve `.rulejig/config.yml`. With no config file, sync installs Core (`always`) rules only and says so. Listed packs install with Core. An unknown pack fails with the pack name and pinned version and changes nothing.
- A 0.3.x upgrade, detected by leftover `.cursor/rules/factory-*.mdc`, writes a generated `.rulejig/config.yml` that selects every non-Core pack in the target release so those rules stay installed.
- The authoring checkout commits `.rulejig/config.yml` with `sdlc/standard` and `host/igor`.
- Consumer action: after `v0.4.6` is tagged and published, commit `.rulejig/config.yml` naming every pack the repo still needs, then re-sync. A repo with no config file drops to Core only. A 0.3.x consumer receives the generated config in the sync PR.

## 0.4.5 — 2026-12-22

- Add public `rj/pr-coverage-floor`: before a PR is opened or updated, product line coverage must be at least 74%. The floor is a PR gate. Post-merge CI/CD and `main` do not enforce it.
- RuleJig measures that floor with `just coverage` (`tools/coverage-gate --all`) and `.github/workflows/pr-coverage.yml`. `just ci-local` and `.github/workflows/ci.yml` keep running tests without a coverage floor.
- Consumer action: after `v0.4.5` is tagged and published, re-sync so `.cursor/rules/rj/pr-coverage-floor.mdc` is present. Repos with product code add a coverage recipe if they do not have one, and fail the PR below 74%.

## 0.4.4 — 2026-12-22

- `factory-rules-sync` and `factory-rules-check` fetch `vX.Y.Z` from the public mirror `https://github.com/kiloz/rulejig.git` when `--source` is omitted. `FACTORY_SOURCE` overrides that URL. A missing tag fails; the tools do not fall back to the default branch.
- Sync writes `.factory/rules-SHA256` and `rules-SOURCE` with `source`, `url`, `tag`, and the source `commit`. SHA-256 uses `sha256sum`, then `shasum -a 256`, then `openssl`. A SHA file written with `shasum` verifies with `sha256sum -c`.
- `--source <local path>` remains the maintainer fast path. `just sync` and `just check` pass this checkout as `--source`.
- Consumer action: after `v0.4.4` is tagged and published, re-sync so `.factory/rules-SOURCE` and `rules-SHA256` match the remote-first contract. Private `kiloz/` rules still need `--source` pointing at the authoring checkout.

## 0.4.3 — 2026-12-22

- Public mirror ships `.github/actions/check`, `.github/actions/sync`, and the reusable `.github/workflows/factory-sync.yml`. `/start` refs resolve at the published tag.
- Offline check compares synced files to `.factory/rules-SHA256` with no network. An edited file fails and is named `DRIFT`.
- Sync `workflow_dispatch` opens or updates one `factory/rules-vX.Y.Z` PR. `auto-merge: true` without `sync-token` fails before a branch is created.
- Publish to GitHub clones the public mirror without a credential and pushes with Basic `x-access-token`. A Bearer header made the first live publish prompt for a username.
- Consumer action: after `v0.4.3` is tagged and published, point `/start` workflows at `@v0.4.3` and run the sync workflow once.

## 0.4.1 — 2026-12-22

- `kiloz/no-interactive-submit-forms` — GitHub issue, PR, and Project writes use `gh`. Do not wait on MCP Submit forms. Harvested from the `www-travel` and `www-travel-data` overlays after a RuleJig session stalled on GitHub plugin `issue_write` create. Private to the `kiloz` namespace; the public mirror does not pack it.
- `kiloz/no-authorship-claims` — no Cursor or agent authorship trailers, comments, or PR text. Harvested from the same two travel overlays.
- `rj/github-parent-issue` — every Story, Task, and Bug has a GitHub parent. Harvested from travel `parent-issue-issuetype2`, without the travel `IssueType2` field.
- `rj/story-open-while-children-open` — do not close a Story, or `Closes #<story>` on a PR, while a child Task or Bug is open.
- `rj/github-project-name-and-url` — refer to a GitHub Project by its title and URL, not by number alone.
- `rj/e2e-prefer-data-testid` — prefer `data-testid` / `getByTestId` in UI tests. Harvested from travel, mydatawiz2, and c_dice locators.
- `rj/no-redact-comments` — do not strip existing comments unless the human asked.
- `kiloz/ui-gates-on-production-build` — Playwright and Lighthouse gates run against `next build` + `next start`, not `next dev`.
- `kiloz/no-unprompted-deviation` — follow the asked change; extra refactors, restyles, and “while we’re here” work wait for a yes.
- `rj/rca-timeline-before-fix` — on a bug, RCA, or CI failure, write a failure timeline and look earlier than the obvious red line. Complements `rj/bug-reproduce-rootcause-regression`.
- Home smoke stays idle until the pointer moves: WebGL context, shader compile, and resize wait for `pointermove` or `pointerdown`. Lighthouse fail output prints TBT, LCP, FCP, Speed Index, and CLS.
- Consumer action: re-sync after `v0.4.1` is tagged, then commit the new namespaced copies under `.cursor/rules/rj/` and `.cursor/rules/kiloz/`.

## 0.4.0 — 2026-12-22

- Rule names are namespaced. Public rules use `rj/<name>` and live in `rules/rj/<category>/`. Private rules use the GitHub org or username that owns them; the current host and MCP rules are `kiloz/igor-llama-swap`, `kiloz/local-model-token-savers`, and `kiloz/mcp-tools`.
- Sync copies those files to `.cursor/rules/rj/` and `.cursor/rules/kiloz/` and removes the old `factory-*.mdc` copies. A 0.3.x pin still syncs and checks `factory-*.mdc` from its tag.
- `rules/packs.yml` records namespace visibility and pack membership. The public mirror packs only `rules/rj/`.
- Consumer action: re-sync after `v0.4.0` is tagged, then commit the namespaced copies and the removed `factory-*.mdc` files.
- The public catalog is a sortable, filterable table of `rj/` rules. Filters persist in the browser. Signed-in `/svc/rules` adds a release dropdown and per-rule changelog history. Private `kiloz/` rules are limited to the owning org session.

## 0.3.10 — 2026-12-22

- Path update only. The host repo `computer_igor` is becoming `computer`, with igor setup in `c-igor/` and the MacBook in `c-zbook/`. Shared rules, the factory MCP hint, and living docs now say `~/_src/computer` and `c-igor/daemon/llama-swap`, `c-igor/scripts/lifecycle`. Root `just swap-*` still works. No rule behavior change.


## 0.3.9 — 2026-12-21

- `factory-story-complete-pr-and-tests` — the full CI-equivalent gate (`just ci-local` or the documented matrix, including the production build) must pass before a PR is opened or updated, not just before a push. GitHub Actions is not the first filter. Harvested from `www-mydatawiz2`, whose local edit of this rule after its PR #48 (an unknown `eslint-disable` rule failed `next build` only in CI) showed up as drift. Re-syncing that repo to 0.3.9 clears its drift.
- `factory-sprint-close-requires-retro` — a sprint stays open until a full `templates/RETRO-sprint.md` retrospective is filed in the product repo. Merged stories do not close the sprint, and the next sprint does not start without that document.

## 0.3.8 — 2026-12-21

- Releases are tagged. `tools/factory-release-tag` (`just release-tag`, `just release-tag-push`) tags each `VERSION` on the first `main` commit that carries it and backfills v0.3.0 and v0.3.3–v0.3.7. `factory-rules-sync --pin` and `factory-rules-check` read an older pin from its tag, so a consumer that is behind passes and only edited or untagged copies fail. `factory-rules-sync` now removes its temp clone (the path was set in a subshell).
- Cross-repo view for single-repo windows: `tools/factory-satellites-status` (`just satellites`) checks every repo under `~/_src`. `just registry` regenerates the Pins table in `harvest/REGISTRY.md`. `factory-satellites.code-workspace` opens the factory repos together for multi-repo sprints. New root `justfile`; `just test` runs the tool tests.
- `factory-large-downloads-use-downloader` — files over 10 MB go through a resumable downloader: `hf download` for Hugging Face, `aria2c` for other hosts, and `curl -C - --retry-all-errors` only as the fallback. Write to a partial file, verify size or sha256 before rename, and run detached with a log. Harvested from the igor 64 GB weight fetch, where curl without `--retry-all-errors` stopped on HTTP/2 stream resets.

## 0.3.7 — 2026-12-18

- `factory-igor-llama-swap` — Igor local models share `127.0.0.1:18080`. Agents start with `just swap-*` and name a purpose id (`code-json`, `story-draft`, `image-storyboard`, `image-consistent`). Retired `just gemma-*` / `just coder-*` / `just flux-*` while the router is the host contract.
- `factory-local-model-token-savers` and `factory-mcp-tools` — narrow chores call `code-json` (aliases `coder`, `qwen2.5-coder-14b`) via `just swap-ask code-json` or `delegate_to_local_coder`. MCP `LLAMA_MODEL` default is `code-json`. Input cap stays 15520 until a 64 GB rebench.
- Harvest: 64 GB kit + llama-swap replaced single-model daemons; visual-factory consumers must pass full catalog context into image prompts (see scifi-factory `factory-00001`).

## 0.3.6 — 2026-12-16


- `factory-dev-rc-daemons` — a healthy rc daemon writes `/run/igor-leases/<project>--<name>.env` and stop deletes it. `dev` expires in 20 minutes. `queue` heartbeats only while a job is in progress (content-refresh poller is the example; `www-travel` and `www-travel-data` adopt it themselves).
- `tools/rc-lease/rc-lease` — acquire, heartbeat, release, status. Same fields the igor idle gate reads.

## 0.3.5 — 2026-12-16

- `tools/factory-mcp` — stdio MCP server: `get_sprint_board`, `search_docs`, `delegate_to_local_coder`.
- `factory-mcp-tools` — call those tools before pasting a board, a doc, or a narrow chore into the frontier context.
- `docs/edd/EDD-FrontierTokenOffload.md` — where frontier tokens go on this host, what the 14B CPU model can take, and which MCP tools are not built yet.
- `tools/factory-mcp/bench_offload.py` — payload, local-model, and stdio end-to-end comparison. Decision (FACT T6): MCP for unread files under 12,000 characters, the board, and docs search; direct `just coder-ask` for a short prompt already in hand. Delegate warns when it truncates a file.
- Input token cap: `LLAMA_MAX_INPUT_TOKENS` 15520 (context 16384 minus 800 completion tokens minus a 64-token margin), counted with llama-server `/tokenize`.

## 0.3.4 — 2026-12-16

- `factory-dev-rc-daemons` — require `reset` (wipe dev DB volume, keep unrelated local data) and `just` with no arguments listing recipes. Names from `www-mydatawiz2` `local-*` and `ue-data-feeds` `serve-*` / `dev-*`.
- `factory-local-model-token-savers` — narrow chores go to igor `qwen2.5-coder-14b` (`just coder-ask`). A frontier bypass must file `harvest/local-model/RCA-*` with verdict `capable` or `fine-tune` before continuing.
- `factory-story-complete-pr-and-tests` and the PR template — File-by-File columns are File, Change, and Review for. Do not use a +/- line-count column.

## 0.3.3 — 2026-12-16

- `factory-dev-rc-daemons` — long-running local dev processes detach (pid + persistent log), return when healthy, and leave an already-healthy daemon running so the terminal stays free. `just test` / `just lint` stay foreground.
- `factory-kill-dev-server-before-spawn` — free the port only when replacing an unhealthy listener; do not kill a healthy rc daemon to spawn a duplicate.

## 0.3.2 — 2026-12-16

- `factory-pr-test-plan-context` — PR Test plan must include host/IP/port, start recipe, auth, copy-paste commands, and pass criteria (no vague checklist-only verification).
- `factory-story-complete-pr-and-tests` — require reviewer-ready Test plan (link to above).
- Shared PR template: expand Test plan section with concrete command expectations.

## 0.3.1 — 2026-12-15

- `factory-prompt-user-browser-device-auth` — when device/browser auth is required, notify the user in chat with URL, code, context, and why; never silent-wait on a terminal session.

## 0.3.0 — 2026-12-15

Meta-factory consolidation: this repo becomes the SoT for shared factory process, rules, agile/retro standards, harvest ledger, and distribution tools.

- Migrate `factory-*.mdc` from `kiloz/computer_igor/factory-rules` v0.2.0 (continue pin here as 0.3.0).
- Add `agile/CHARTER.md` (~1-day sprints, DoD, roles).
- Add `templates/RETRO-sprint.md` and `templates/SPRINT-plan.md` (burndown, unplanned why, ≥3/≥3, short-mid-long).
- Add `tools/factory-rules-sync`, `factory-rules-check`, `factory-maturity-scan`, `factory-retro-burndown`.
- Seed `harvest/REGISTRY.md` + `harvest/LEDGER.md`.
- Document pin/sync in `docs/edd/EDD-Distribution.md` and runbooks.

## Prior history (computer_igor/factory-rules)

### 0.2.0 — 2026-12-15

- `factory-source-of-truth-no-symlink-pointers` — store work at one SoT; no symlink file mirrors (with platform exceptions).

### 0.1.0 — 2026-12-15

Initial extraction from `kiloz/www-mydatawiz2` into `kiloz/computer_igor` as host SoT for cross-repo factory process.

- `factory-bug-reproduce-rootcause-regression`
- `factory-docs-runbooks-freshness`
- `factory-kill-dev-server-before-spawn`
- `factory-story-complete-pr-and-tests`
- `AGENTS.fragment.md` + generalized PR template
