## Summary

- Closes / addresses issue(s): #
- SDLC Phase: `[ ] Expansion` | `[ ] Consolidation (Refactor / Simplify)`
- Factory rules pin: `v0.4.18` (`kiloz/rulejig-private`)

## File-by-File Change Guide (Required on Every PR)

Do not put +/- line counts in this table. Describe the change so the reviewer knows what to inspect.

| File | Change | Review for |
| :--- | :--- | :--- |
| `path/to/file` | What this file does differently | The behavior, contract, or risk to check |

## Agent Critical Code Review (Required on Every PR)

- **Simplicity & Complexity:** Are any functions approaching the repo complexity ceiling or adding unnecessary indirection?
- **Security / AuthZ / tenancy (if applicable):** Confirm isolation, no plaintext secrets/PATs, checks on every sensitive route.
- **Contract parity (if multi-language):** Shared contracts remain aligned across packages/services.
- **Operational maintainability & runbooks:** Idempotent/inspectable ops? Runbooks have mission title, Contents ToC, and when/why + recipe + help in the same file?
- **Docs & RunBooks Freshness:** Explicitly assert that `docs/edd/` and `docs/runbook/` (as applicable) are up to date (see `rj/docs-runbooks-freshness.mdc`).
- **Known trade-offs / next follow-up:** Remaining work logged as an issue.

## Automated Verification & Regression Gates

- [ ] Repo lint / typecheck / unit / build gates pass (list **exact commands** used)
- [ ] PR coverage floor >= 74% (`just coverage` or the repo recipe; `rj/pr-coverage-floor`). Not a CI/CD / `main` gate
- [ ] E2E / integration gates pass or N/A with reason
- [ ] Security / tenancy tests pass when relevant
- [ ] Living docs (`docs/edd|runbook|agile` as applicable) updated if behavior, ops, or architecture changed

## Manual / smoke Test plan (reviewer-ready)

Per `rj/pr-test-plan-context.mdc` — do **not** leave vague “human review” / “smoke endpoint” items:

- **Where:** host + URL (igor loopback vs laptop → `http://10.10.10.2:<port>`); label DB loopbacks (`127.0.1.N`) separately from HTTP
- **Start:** exact recipe + bind address/port
- **Auth:** headers / keys or N/A
- **Commands:** copy-paste `curl`/CLI/browser steps
- **Pass:** status / key fields / latency; mark optional steps when the lake/service is absent

## Rollback / Risk Notes

-
