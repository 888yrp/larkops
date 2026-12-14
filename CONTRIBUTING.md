# Contributing

LarkOps is a small, opinionated skill. Before adding a rule, ask:

1. Does it solve a real failure mode from a real project?
2. Can it be written as a gate, command, or template?
3. Does it have an example/evidence?

## Development

```bash
git clone https://github.com/888yrp/larkops.git
cd larkops
python3 scripts/task_tree.py examples/plan.json --main-record-id recTEST --out /tmp/larkops-out
```

## Versioning

- Update `VERSION`.
- Update `CHANGELOG.md`.
- Add `docs/migrations/<from>-to-<to>.md` for schema/flow changes.
- Tag the release: `git tag v0.x.y`.

## Style

- Chinese first, English terms where useful.
- Prefer short sentences and concrete examples.
- No claims without evidence.
- Do not add a table/field unless it changes a decision.

## License

By contributing, you agree your contributions are licensed under MIT.
