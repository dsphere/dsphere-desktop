# Keyboard, mouse and controls

Desktop `act` uses a fresh operationId on the gateway and one of these params objects (all include observationId):

- `{action:"click", candidate:"current opaque candidate"}` or `{action:"type", candidate:"current opaque candidate", text:"bounded Unicode text"}`. Prefer these for clearly identified enabled controls; type requires `set_value` support and non-empty text (empty text refuses `TEXT_INVALID`; to clear a field, click its candidate, then key `a` with `cmd` on macOS or `ctrl` on Windows, and key `delete`). Tokens are bound to that observation and foreground window. Do not combine candidate with coordinates, button/count or drag endpoints. Unsupported/disabled/foreign/stale candidates refuse. Observe again to verify input; never automatically retry refused or uncertain element actions as coordinate actions.

Coordinates are pixels of the returned image. Its long edge is at most 1366; the runtime maps each pixel to the display (`scale`, `displayWidth`, `displayHeight`). Never resize the image or scale coordinates yourself.

- `{action:"click", x, y, button?:"left"|"right"|"middle", count?:1|2|3, modifiers?:[...]}`.
- `{action:"move", x, y}` moves the pointer for hover/tooltips without clicking.
- `{action:"mouse_down", x, y, button?, modifiers?}` and `{action:"mouse_up", x, y, button?, modifiers?}` send split press/release events for custom drag or hold interactions.
- `{action:"drag", x, y, toX, toY, button?:"left"|"right"|"middle"}`; bounded 500 ms drag.
- `{action:"scroll", x, y, direction:"up"|"down"|"left"|"right", amount?:1..20}`.
- `{action:"type", text:"bounded Unicode text", paste?:boolean}` types into the observed foreground application, at its existing focus. It does not automatically clear a field. Use a selection shortcut first when appropriate. On macOS, `paste: true` inserts via clipboard paste (`Cmd+V`) while saving and restoring the user's clipboard (useful for CJK or non-ASCII text in apps that drop synthetic Unicode).
- `{action:"key", key:"l", modifiers:["ctrl"]}` supports letters, digits, standard punctuation (`-`, `=`, `[`, `]`, `\`, `;`, `'`, `,`, `.`, `/`, `` ` ``), return, tab, escape, backspace, delete, space, arrows, home, end, pageup, pagedown and f1–f12; modifiers ctrl, alt (`option`), shift, win (`cmd`). Use `cmd` for macOS shortcuts such as select all. When `modifiers` is omitted, xdotool-style combo strings (e.g. `"cmd+shift+s"`, `"ctrl+c"`, `"BackSpace"`, `"Page_Down"`) are also accepted.
- `{action:"hold_key", key:"space", modifiers?:[...], durationMs?:50..5000}` holds a key for `durationMs` (default 500 ms) before releasing.
- `{action:"wait", durationMs?:100..5000}` pauses for `durationMs` (default 1000 ms) without sending input and consumes the observation.
- Claude `computer_20251124` verb aliases are accepted on desktop `act`: `left_click`, `right_click`, `middle_click`, `double_click`, `triple_click`, `mouse_move`, `left_mouse_down`, `left_mouse_up`, `left_click_drag`.
- Optional `reuseObservation: true` on desktop `act` keeps the current observation reusable for up to 5 seconds / 4 steps while foreground identity and display geometry stay unchanged (still requiring a unique `operationId` per step; immediately revoked on refusal or uncertainty). Optional `screenshotOnRefusal: true` (or `readback: "visual"`) attaches `refusalObservation` with a fresh MCP image block on pre-dispatch refusal.
- `{action:"shortcut", shortcut:"launcher"}` opens the visible OS launcher. Observe, type an app name, observe/select the matching result and verify the new application. No raw shell/process/file tool is exposed.

Window `act` retains `{observationId,candidate,action,text?,key?,foreground?,shortcut?,direction?,amount?,dangerous?}`. Without a candidate it also accepts `{observationId, action:"click", x, y, button?, count?, foreground?, dangerous?}` in pixels of the window screenshot released with that same observation (`includeScreenshot: true`); otherwise `WINDOW_IMAGE_REQUIRED`. The point must land on a window of the approved application (`TARGET_OCCLUDED` otherwise). Both window and desktop `act` accept `dangerous: true`: the person confirms the step in the expanded top bar on Windows and macOS first. The runtime also asks on its own for a click on a control labelled delete/remove/erase/uninstall/discard/destroy/wipe/purge/empty trash/empty recycle bin/format disk or drive or 删除/移除/清空/卸载/销毁/抹掉/格式化 (coordinate clicks: the smallest candidate containing the point), every `application.kill` and Shift+Delete. Refusals: `CONFIRMATION_DECLINED` (Cancel, Escape, Enter, takeover or Stop), `CONFIRMATION_EXPIRED` (timeout) and `CONFIRMATION_UNAVAILABLE`; none sends input. Its shortcuts are save, save-as, select-all, undo, redo and find; its keys are the published navigation keys. Foreground remains separately approved. Desktop actions are always foreground after explicit visual approval.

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
