# Explorer and Finder

On Windows x64 or macOS arm64 check the connected catalog for `explorer`. Use an approved desktop session. Bring the intended window to the foreground through an approved step and observe again. Use the returned target ID and send the desired surface in `observe` params.

On macOS, use the same `explorer` request in a local Finder folder. Use the app’s object interface when Automation is already available. The folder method is `finder`. Require Accessibility and Screen Recording. Finder inspection is limited to ordinary local, non-hidden entries. Links, application packages, cloud items and virtual folders can make the object view unavailable. The `recycle` operation uses Trash. The same top bar expands for confirmation on both platforms.

```json
{"target":"<approved-target>","surface":"explorer"}
```

Read `evidence.surface` first. For API-first runtimes, follow [the observation order](../capability-discovery.md#api-first-desktop-tasks). Legacy observations include controls and a screenshot. When the method is `ui-automation` and `dispatched` is false, continue with the existing UI actions on this observation. This also covers file pickers. Never switch routes after a denial, changed target, uncertain dispatch or incomplete readback.

For a native view, send one `act` with a fresh operation ID. Example params follow.

```json
{"observationId":"<current>","action":"explorer","command":{"operation":"select","item":"<item-id>"}}
```

With `shell-com` or `finder`, inspect `folder`, `items` and `truncated`. At most 100 entries are exposed. Bind the current item by its returned `id`. Use the full name including extension. A missing item in a truncated view proves nothing. Each filesystem change requires its own local decision. Do not propose a conflicting destination or a path.

| Operation | Fields in command |
|---|---|
| `select`, `open-folder` | `item` for a listed entry or a child folder respectively |
| `create-folder` | `name` for one new child |
| `rename` | `item` for a file and a single new `name` |
| `copy`, `move` | File `item` and listed child folder ID in `destination` |
| `recycle` | File `item` to send to the Recycle Bin |

For typed file requests, see [files](filesystem.md). For an active console, see [terminal](shell.md).

[Capability index](../capability-index.md)
