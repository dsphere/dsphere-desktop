# Keyboard, mouse and controls

Desktop `act` uses a fresh operationId on the gateway and one of these params objects (all include observationId):

- `{action:"click", candidate:"current opaque candidate"}` or `{action:"type", candidate:"current opaque candidate", text:"bounded Unicode text"}`. Prefer these for clearly identified enabled controls; type requires `set_value` support and non-empty text (empty text refuses `TEXT_INVALID`; to clear a field, click its candidate, then key `a` with `ctrl` and key `delete`). Tokens are bound to that observation and foreground window. Do not combine candidate with coordinates, button/count or drag endpoints. Unsupported/disabled/foreign/stale candidates refuse. Observe again to verify input; never automatically retry refused or uncertain element actions as coordinate actions.

- `{action:"click", x, y, button?:"left"|"right"|"middle", count?:1|2|3}`.
- `{action:"drag", x, y, toX, toY, button?:"left"|"right"|"middle"}`; bounded 500 ms drag.
- `{action:"scroll", x, y, direction:"up"|"down"|"left"|"right", amount?:1..20}`.
- `{action:"type", text:"bounded Unicode text"}` types into the observed foreground application, at its existing focus. It does not automatically clear a field. Use a selection shortcut first when appropriate.
- `{action:"key", key:"l", modifiers:["ctrl"]}` supports letters, digits, return, tab, escape, backspace, delete, space, arrows, home, end, pageup, pagedown and f1–f12; modifiers ctrl, alt, shift, win.
- `{action:"shortcut", shortcut:"launcher"}` opens the visible OS launcher. Observe, type an app name, observe/select the matching result and verify the new application. No raw shell/process/file tool is exposed.

Window `act` retains `{observationId,candidate,action,text?,key?,foreground?,shortcut?,direction?,amount?,dangerous?}`. Both window and desktop `act` accept `dangerous: true`: the person confirms the step in the expanded Windows top bar or macOS native dialog first. The runtime also asks on its own for a click on a control labelled delete/remove/erase/uninstall/discard/destroy/wipe/purge/empty trash/empty recycle bin/format disk or drive or 删除/移除/清空/卸载/销毁/抹掉/格式化 (coordinate clicks: the smallest candidate containing the point), every `application.kill` and Shift+Delete. Refusals: `CONFIRMATION_DECLINED` (Cancel, Escape, Enter, takeover or Stop), `CONFIRMATION_EXPIRED` (Windows timeout) and `CONFIRMATION_UNAVAILABLE`; none sends input. Its shortcuts are save, save-as, select-all, undo, redo and find; its keys are the published navigation keys. Foreground remains separately approved. Desktop actions are always foreground after explicit visual approval.

Every action consumes its observation. Always observe again before the next action. Out-of-bounds coordinates, changed display geometry or changed keyboard focus refuse. Other monitors are not included. A popup on the approved primary desktop remains inside visual scope; a window-mode popup outside the exact window grant needs new approval.

`verified` confirms a driver effect, not overall task completion. `delivered-unverified` requires fresh image/readback to verify the effect. `refused` reports a typed allowlisted reason without raw content. `outcome-unknown` forbids blind replay. `operation.status` places operationId at the gateway level, not inside params. Resume requires the person's local Resume control and fresh observation. Close with `session.close` on completion/cancel; connector EOF also revokes.

## Long text

Text input remains limited to 4096 UTF-8 bytes, with no NUL characters. Long
payloads use a bounded execution allowance up to 120 seconds; the connector
allows up to 128 seconds for the corresponding response. Allow at least that
long at the external client boundary instead of imposing a 20-second timeout
on long typing. This does not change input pacing or guarantee completion under
every provider/load. Stop, takeover, focus changes, disconnect and expiry still
interrupt execution. A timeout or partial result requires fresh inspection and
must never trigger automatic retyping. Ordinary actions retain their existing
deadline, and every completed text action still requires fresh effect evidence.

[Timing diagnostics](../guidance/timing.md)

[Capability index](../capability-index.md)
