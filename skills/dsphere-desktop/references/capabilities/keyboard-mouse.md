# Keyboard, mouse and controls

Desktop `act` uses a fresh operationId on the gateway and one of these params objects (all include observationId):

- `{action:"click", candidate:"current opaque candidate"}` or `{action:"type", candidate:"current opaque candidate", text:"bounded Unicode text", existingText?:"replace"|"insert"}`. Prefer these for clearly identified enabled controls; type requires `set_value` support and non-empty text (empty text refuses `TEXT_INVALID`; to clear a field, click its candidate, then key `a` with `cmd` on macOS or `ctrl` on Windows, and key `delete`). Tokens are bound to that observation and foreground window. Do not combine candidate with coordinates, button/count or drag endpoints. Unsupported/disabled/foreign/stale candidates refuse. Observe again to verify input; never automatically retry refused or uncertain element actions as coordinate actions.

Typing into a field that already has text needs `existingText`. `replace` sets the whole value of the field, and `insert` keeps the text and types at the cursor. Without it, a field whose value would be replaced refuses `TEXT_EXISTS`: nothing is sent and the observation stays valid, so read the text and decide. `REPLACE_UNSUPPORTED` means that this control cannot be replaced in one step: select its text first, then type without a candidate.

Coordinates are pixels of the returned image. Its long edge is at most 1366; the runtime maps each pixel to the display (`scale`, `displayWidth`, `displayHeight`). Never resize the image or scale coordinates yourself.

- `{action:"click", x, y, button?:"left"|"right"|"middle", count?:1|2|3, modifiers?:[...]}`.
- `{action:"move", x, y}` moves the pointer for hover/tooltips without clicking.
- `{action:"mouse_down", x, y, button?, modifiers?}` and `{action:"mouse_up", x, y, button?, modifiers?}` send split press/release events for custom drag or hold interactions.
- Stop, takeover, session end or a lost driver releases a button or key that the session still holds. The release happens where the pointer is, so an unfinished drag can drop there. Do not send `mouse_up` for it afterwards. Observe again, then restart the gesture if the task still needs it.
- `{action:"drag", x, y, toX, toY, button?:"left"|"right"|"middle", via?:[{x, y}, ...], durationMs?:100..10000}`. `via` has 1 to 18 points that the drag passes in order, for a curve, a lasso or a slow drop target. The default duration is 500 ms.
- `{action:"scroll", x, y, direction:"up"|"down"|"left"|"right", amount?:1..100, modifiers?:[...]}`. `modifiers` are held during the scroll, for example `ctrl` to zoom on Windows. How far one unit moves depends on the platform and the application, so check the first scroll.
- `{action:"type", text:"bounded Unicode text", paste?:boolean}` types into the observed foreground application, at its existing focus. It does not automatically clear a field. Use a selection shortcut first when appropriate. On macOS, `paste: true` inserts via clipboard paste (`Cmd+V`) while saving and restoring the user's clipboard (useful for CJK or non-ASCII text in apps that drop synthetic Unicode).
- `{action:"key", key:"l", modifiers?:["ctrl"], repeat?:1..100}` supports letters, digits, standard punctuation (`-`, `=`, `[`, `]`, `\`, `;`, `'`, `,`, `.`, `/`, `` ` ``), return, tab, escape, backspace, delete, forward_delete, space, arrows, home, end, pageup, pagedown and f1–f12. On macOS `delete` deletes backwards, like the Mac key, and `forward_delete` deletes forwards. On Windows both delete forwards; modifiers ctrl, alt (`option`), shift, win (`cmd`). Use `cmd` for macOS shortcuts such as select all. When `modifiers` is omitted, xdotool-style combo strings (e.g. `"cmd+shift+s"`, `"ctrl+c"`, `"BackSpace"`, `"Page_Down"`) are also accepted. `repeat` presses the key that many times in one action. Return, Space and keys that need the person's confirmation refuse `REPEAT_UNSUPPORTED`. If another application comes to the front, the presses stop: the receipt says `READBACK_REQUIRED` and `presses` has the number sent.
- `{action:"hold_key", key:"space", modifiers?:[...], durationMs?:50..100000}` holds a key for `durationMs` (default 500 ms) before releasing. It is released early if another application comes to the front. `hold_key` and `wait` also work after a control read without an image.
- `{action:"wait", durationMs?:100..100000}` pauses for `durationMs` (default 1000 ms) without sending input and consumes the observation. Stop and takeover end it at once. Some clients give up on a call after about 60 seconds: use several shorter waits there.
- Claude `computer_20251124` verb aliases are accepted on desktop `act`: `left_click`, `right_click`, `middle_click`, `double_click`, `triple_click`, `mouse_move`, `left_mouse_down`, `left_mouse_up`, `left_click_drag`.
- Optional `reuseObservation: true` on desktop `act` keeps the current observation reusable for up to 5 seconds / 4 steps while foreground identity and display geometry stay unchanged (still requiring a unique `operationId` per step; immediately revoked on refusal or uncertainty). A first action after 5 seconds still runs, as an ordinary single-use action; check `observationReusable` in the receipt. Reuse only steps that do not depend on the previous step's result, and read the screen after the last one. Optional `screenshotOnRefusal: true` (or `readback: "visual"`) attaches `refusalObservation` with a fresh MCP image block on pre-dispatch refusal.
- `{action:"shortcut", shortcut:"launcher"}` opens the visible OS launcher, also when no window is in front (an empty desktop). Observe, type an app name, observe/select the matching result and verify the new application. No raw shell/process/file tool is exposed.

Window `act` retains `{observationId,candidate,action,text?,key?,foreground?,shortcut?,direction?,amount?,dangerous?}`. Without a candidate it also accepts `{observationId, action:"click", x, y, button?, count?, foreground?, dangerous?}` in pixels of the window screenshot released with that same observation (`includeScreenshot: true`); otherwise `WINDOW_IMAGE_REQUIRED`. The point must land on a window of the approved application (`TARGET_OCCLUDED` otherwise). Both window and desktop `act` accept `dangerous: true`: the person confirms the step in the expanded top bar on Windows and macOS first. The runtime also asks on its own for a click on a control labelled delete/remove/erase/uninstall/discard/destroy/wipe/purge/empty trash/empty recycle bin/format disk or drive or 删除/移除/清空/卸载/销毁/抹掉/格式化 (coordinate clicks: the smallest candidate containing the point), a click on a button, link, menu item or image labelled send/pay/submit or 发送/提交/支付/付款, Return or Space on a focused button with one of these labels (on macOS also Return for a dialog's default button), every `application.kill`, Shift+Delete, and Command+Delete on macOS. Refusals: `CONFIRMATION_DECLINED` (Cancel, Escape, Enter, takeover or Stop), `CONFIRMATION_EXPIRED` (timeout) and `CONFIRMATION_UNAVAILABLE`; none sends input. Its shortcuts are save, save-as, select-all, undo, redo and find; its keys are the published navigation keys. Foreground remains separately approved. Desktop actions are always foreground after explicit visual approval.

Every action consumes its observation. Always observe again before the next action. Out-of-bounds coordinates, changed display geometry or changed keyboard focus refuse. Other monitors are not included. A popup on the approved primary desktop remains inside visual scope; a window-mode popup outside the exact window grant needs new approval.

`verified` confirms a driver effect, not overall task completion. `delivered-unverified` requires fresh image/readback to verify the effect. `refused` reports a typed allowlisted reason without raw content. `outcome-unknown` forbids blind replay. `operation.status` places operationId at the gateway level, not inside params. Resume requires the person's local Resume control and fresh observation. Close with `session.close` on completion/cancel; connector EOF also revokes.

## Several steps in one call

With `fastSteps.version:1` in the catalog, a [fast session](session.md#fast-mode) accepts 2 to 6 planned steps in one `act`. Use it when the next steps are already clear, such as click a field, type and press Return. Start from a complete control read (`purpose:"controls"`) or an image-free window read. `params` holds only `observationId` and `steps`:

```json
{"method":"act","sessionId":"<session>","operationId":"search","params":{"observationId":"<current>","steps":[{"action":"click","candidate":"<field>"},{"action":"type","candidate":"<field>","text":"headlamps"},{"action":"key","key":"return","waitForChangeMs":500,"expect":{"role":"Text","label":"Results"}}]}}
```

- **Actions:** `click`, `type` and `key`, and in a window also `scroll`. No coordinates. A click names a control. In a window, every step names one. Text has no line break or tab. Use a `key` step instead.
- **Naming a control:** use a `candidate` from the cited read, also in later steps. For a control that appears later, use `"control":{"role":"MenuItem","label":"Save"}` with the exact role and label.
- **Options of a step:** `expect` (a role and label that must be there afterwards), `waitForChangeMs`, `dangerous`, `existingText` for desktop typing, `modifiers` and `repeat` for desktop keys and `foreground` for window steps.

The connector sends the steps one at a time and reads the screen after each one. It sends the next step only if the read is complete, the foreground is the same and the control matches exactly one enabled control. Each step has its own operation ID (`search-1`, `search-2`), permission check and danger question. No step starts later than 20 seconds after the first one.

`result.steps` has one receipt for each step that was sent, and `result.readback` the latest read. `result.stopped` is present if a later step was not sent or a check failed. `after` is the number of steps sent and `code` the reason, for example `CONTROL_MISSING`, `CONTROL_AMBIGUOUS`, `EXPECTATION_NOT_MET`, `READBACK_INCOMPLETE`, `FOCUS_CHANGED`, `OUTCOME_UNKNOWN` or `STEPS_TIME_LIMIT`. `reason` says why a read is incomplete. With `uncertain`, that operation may have been sent: check it with `operation.status`. Continue from the latest read. **Never send the whole list again.** A refusal with `dispatched:false` means that nothing was sent, and `step` names the wrong step.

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
