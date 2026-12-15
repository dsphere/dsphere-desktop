# Calendar and reminders

For a local file use `calendar-event`. To change an account use [account authorization](../guidance/accounts.md). A successful addition affects the real calendar or reminder list. Windows uses Microsoft Graph. macOS uses EventKit.

Use the [utility request and consent rules](../guidance/utility.md). See the [command contract](../contracts/calendar.json) for exact field names, types and input counts.

|Operation inside command|Arguments and behavior|
|---|---|
|`calendar-event`|Create an ICS with title, UTC start and end such as 20261224T180000Z, optional location. Reuse uid to prepare an update or set cancel true with uid. No automatic import or invitations.|

|Operation|Required command fields|Inputs|Output|
|---|---|---|---|
| `calendar-list` | — | 0 | — |
| `calendar-add` | `title`, `start`, `end` | 0 | — |
| `reminders-list` | — | 0 | — |
| `reminder-add` | `title` | 0 | — |

Use UTC `YYYYMMDDTHHMMSSZ`. Check the returned event or reminder and date. For other accounts see [Outlook](outlook.md) and [Feishu](feishu.md).

## Prepare an event file

Example `request`

```json
{"output":"review.ics","command":{"operation":"calendar-event","title":"Review","start":"20270101T090000Z","end":"20270101T093000Z"}}
```

Keep the returned `uid` when preparing an update. An ICS file alone does not add the event to anyone’s calendar.

[Capability index](../capability-index.md)
