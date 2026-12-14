# Migrations

Each schema/flow change gets a file here:

`0.1.0-to-0.2.0.md`

Template:

```markdown
# Migration 0.1.0 → 0.2.0

## Why
...

## Field changes
| Table | Field | Change | Old data |
|---|---|---|---|

## Steps
1. Back up field-list JSON.
2. ...

## Rollback
1. ...

## Verification
- [ ] New record can be written
- [ ] Old record can be read
- [ ] Views work
```
