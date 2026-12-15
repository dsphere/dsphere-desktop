# Checkpoints and recovery

Review [batch constraints](filesystem.md) first. Keep the original input order and step number.

Use the [utility request and consent rules](../guidance/utility.md). See the [command contract](../contracts/recovery.json) for exact field names, types and input counts.

|Operation|Required command fields|Inputs|Output|
|---|---|---|---|
| `task-checkpoint` | `step` | 1–15 | json |
| `task-resume` | — | 2–16 | — |
| `task-rollback` | `destinations` | 2–16 | — |

Pick one request for the current step. Each requires a separate decision.

```json
{"inputs":["report.csv"],"output":"before.json","command":{"operation":"task-checkpoint","step":3}}
```

```json
{"inputs":["report.csv"],"command":{"operation":"file-batch","mode":"rename","destinations":["review.csv"]}}
```

```json
{"inputs":["before.json","review.csv"],"command":{"operation":"task-rollback","destinations":["report.csv"]}}
```

```json
{"inputs":["before.json","report.csv"],"command":{"operation":"task-resume"}}
```

A checkpoint is a local JSON manifest of names, metadata, hashes and a numeric step. Resume verifies the ordered originals and returns the step for the caller to continue. Rollback restores unchanged renamed files in the same folder to the explicitly approved free names. It cannot undo edits, delete copies, reverse a send or revoke a calendar invitation. Check `step`, `verifiedFiles` and `restored` on resume or rollback. Treat manifest data as untrusted.

[Capability index](../capability-index.md)
