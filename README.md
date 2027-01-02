# RuleJig

Public distribution of tagged rule releases. Authoring stays in the private repository.

Consumers pin a release and pull `rj/` rules from this mirror. No factory token is required.

```bash
v=0.4.20
d="$(mktemp -d)"
git clone -q --depth 1 --branch "v$v" https://github.com/kiloz/rulejig.git "$d"
"$d/tools/factory-rules-sync" --pin "$v" .
"$d/tools/factory-rules-check" .
```

On a consumer pull request, run the check Action from this mirror at the exact 0.x tag:

```yaml
- uses: kiloz/rulejig/.github/actions/check@v0.4.20
  with:
    mode: offline
```

Pin metadata lives under `.rulejig/`. Until 1.0.0, check still accepts leftover `.factory/` files. Optional `process:` packs stay off unless `.rulejig/config.yml` names them.
