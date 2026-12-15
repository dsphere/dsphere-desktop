# Outlook mail and calendar

Check [account permissions](../guidance/accounts.md). Select the message and attachment using returned IDs. A draft is unsent. An event changes the real calendar. Check the selected account after a submission.

Use the [utility request and consent rules](../guidance/utility.md). See the [command contract](../contracts/outlook.json) for exact field names, types and input counts.

|Operation|Required command fields|Inputs|Output|
|---|---|---|---|
| `outlook-search` | `query` | 0 | — |
| `outlook-attachments` | `message` | 0 | — |
| `outlook-attachment` | `message`, `attachment` | 0 | new file |
| `outlook-draft` | `to`, `subject`, `body` | 0 | — |
| `outlook-reply-draft` | `message`, `body` | 0 | — |
| `outlook-calendar` | — | 0 | — |
| `outlook-event` | `title`, `start`, `end` | 0 | — |

## Look up messages

Example `request`

```json
{"command":{"operation":"outlook-search","query":"Project review"}}
```

Resolve a single message ID, then list its attachments before requesting a download.

[Capability index](../capability-index.md)
