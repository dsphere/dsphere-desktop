# Notes and Photos

These operations require macOS, the corresponding library permission and available local content. Follow [account guidance](../guidance/accounts.md). Verify the exact note or album and confirm export results locally.

Use the [utility request and consent rules](../guidance/utility.md). See the [command contract](../contracts/personal.json) for exact field names, types and input counts.

|Operation|Required command fields|Inputs|Output|
|---|---|---|---|
| `notes-search` | `query` | 0 | — |
| `notes-create` | `title`, `body` | 0 | — |
| `notes-update` | `target`, `body` | 0 | — |
| `photos-search` | `query` | 0 | — |
| `photos-album` | `title` | 0 | — |
| `photos-import` | `title` | 1 | — |
| `photos-export` | `target` | 0 | png |

## Find a local note on macOS

Example `request`

```json
{"command":{"operation":"notes-search","query":"Project review"}}
```

Use the returned note ID to append text only when requested.

[Capability index](../capability-index.md)
