# System, displays and settings

Read the requested status before changing settings. Verify display or sound changes independently. Notifications show a bounded view.

Use the [utility request and consent rules](../guidance/utility.md). See the [command contract](../contracts/system.json) for exact field names, types and input counts.

|Operation inside command|Arguments and behavior|
|---|---|
|`system-info`, `applications`, `settings`|Read OS, locale, storage and displays, application names, or current settings.|
|`notifications`|Supply app and seconds from 0 to 15. Only matching visible notifications in supported notification views. No match cannot establish absence of a notification.|
|`volume`, `display`, `accessibility`|Set percent 0–100, primary width and height, or high contrast enabled. Confirm observed state. Device support varies.|

|Operation|Required command fields|Inputs|Output|
|---|---|---|---|
| `power-status` | — | 0 | — |
| `removable-drives` | — | 0 | — |

## Inspect the display configuration

Example `request`

```json
{"command":{"operation":"system-info"}}
```

Inspect `os` and `displays` in the approved local result before requesting a display change.

[Capability index](../capability-index.md)
