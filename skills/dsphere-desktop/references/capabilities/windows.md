# Windows, dialogs and waits

Use fresh window identifiers after every transition. Reobserve after a wait. A watch lasts one call, with a budget of 1–15 seconds. Windows checks input idle and macOS checks accessibility busy state.

Use the [utility request and consent rules](../guidance/utility.md). See the [command contract](../contracts/windows.json) for exact field names, types and input counts.

|Operation inside command|Arguments and behavior|
|---|---|
|`dialog-open`, `dialog-folder`, `dialog-save`|Approved foreground system panel only. Open one input, choose the folder, or propose output. Check the resulting application or file.|
|`window-list`, `window-activate`|Listing requires review. To bring a known window forward, pass an exact returned target or an exact unique title from current evidence. Check the live session policy. A partial inventory cannot prove title uniqueness. Verify the new foreground with a fresh observation before input.|
|`window-place`, `window-maximize`, `window-minimize`, `window-restore`|Operate the foreground window. Place uses x, y, width, height in OS window coordinates.|

|Operation|Required command fields|Inputs|Output|
|---|---|---|---|
| `wait-for-window` | `title`, `seconds` | 0 | — |
| `wait-for-element` | `label`, `seconds` | 0 | — |
| `wait-for-idle` | `seconds` | 0 | — |
| `ui-watch` | `seconds` | 0 | — |

A wait or dialog submission alone cannot verify the requested outcome. See [readiness](../readiness.md).

## Wait for a window

Example `request`

```json
{"command":{"operation":"wait-for-window","title":"Report","seconds":3}}
```

Observe again and verify the title and foreground identity.

[Capability index](../capability-index.md)
