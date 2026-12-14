# Capabilities and result truth

Read the connected catalog first. Gateways accept method, optional instance, sessionId, operationId, and params. Metadata discovery never starts a runtime. Select an explicit instance on the first gateway call if necessary.

`session.request` accepts `{scope: "desktop" | "windows", provider?: "actual-provider-id", reason?: "plain text up to 500 characters"}`. Scope defaults to windows for older clients. Both platforms accept optional booleans `foreground` for window scope and `applicationControl` for desktop scope. Both default to false. The top bar shows the scope, destination and duration. Only the person can choose Yes. No client argument grants approval.

`observe` takes `{target: "returned opaque target ID", includeScreenshot?: boolean}` and returns an observationId and `validForMs` (60000): an action citing it after that is refused with `OBSERVATION_EXPIRED`; one citing an observation that is no longer the latest, or was consumed by an action, is refused with `OBSERVATION_STALE`. Desktop scope defaults to a primary-display PNG MCP image block plus foreground-window accessibility `elements`. Each element has an opaque `candidate`, role, label, safe value, supported actions, enabled/selected state when known and physical screen `frame {x,y,w,h}`. `accessibility` reports source, status (`complete`, `partial`, `unavailable`, `timeout`), complete flag, element count and elapsed milliseconds. At most 256 controls, depth 25, 500 ms traversal and 2 seconds enrichment; a screen with more controls keeps the first 256 and reports `partial`. Absence of controls does not mean absence on screen. On Windows, a Chromium page that only MSAA exposes is read through MSAA; password fields are never candidates and their values are never read. UIA failure never invalidates an otherwise valid screenshot. Consume the image, not base64 text. Coordinates use its native width/height; no client scaling. Window mode retains bounded candidates and conservative optional images; a window with more than 256 controls keeps the first 256 with `elementsTruncated: true`, `complete: false` and no image (a `controls`-narrowed read still refuses `OBSERVATION_TOO_LARGE`).

Desktop `act` uses a fresh operationId on the gateway and one of these params objects (all include observationId):

- `{action:"click", candidate:"current opaque candidate"}` or `{action:"type", candidate:"current opaque candidate", text:"bounded Unicode text"}`. Prefer these for clearly identified enabled controls; type requires `set_value` support and non-empty text (empty text refuses `TEXT_INVALID`; to clear a field, click its candidate, then key `a` with `ctrl` and key `delete`). Tokens are bound to that observation and foreground window. Do not combine candidate with coordinates, button/count or drag endpoints. Unsupported/disabled/foreign/stale candidates refuse. Observe again to verify input; never automatically retry refused or uncertain element actions as coordinate actions.

- `{action:"click", x, y, button?:"left"|"right"|"middle", count?:1|2|3}`.
- `{action:"drag", x, y, toX, toY, button?:"left"|"right"|"middle"}`; bounded 500 ms drag.
- `{action:"scroll", x, y, direction:"up"|"down"|"left"|"right", amount?:1..20}`.
- `{action:"type", text:"bounded Unicode text"}` types into the observed foreground application, at its existing focus. It does not automatically clear a field. Use a selection shortcut first when appropriate.
- `{action:"key", key:"l", modifiers:["ctrl"]}` supports letters, digits, return, tab, escape, backspace, delete, space, arrows, home, end, pageup, pagedown and f1–f12; modifiers ctrl, alt, shift, win.
- `{action:"shortcut", shortcut:"launcher"}` opens the visible OS launcher. Observe, type an app name, observe/select the matching result and verify the new application. No raw shell/process/file tool is exposed.

Window `act` retains `{observationId,candidate,action,text?,key?,foreground?,shortcut?,direction?,amount?,dangerous?}`. Both window and desktop `act` accept `dangerous: true`: the person confirms the step on the Windows top bar or in the macOS native dialog first. The runtime also asks on its own for a click on a control labelled delete/remove/erase/uninstall/discard/destroy/wipe/purge/empty trash/empty recycle bin/format disk or drive or 删除/移除/清空/卸载/销毁/抹掉/格式化 (coordinate clicks: the smallest candidate containing the point), every `application.kill` and Shift+Delete. Refusals: `CONFIRMATION_DECLINED` (Cancel, Escape, Enter, 60 s, takeover or Stop) and `CONFIRMATION_UNAVAILABLE`; neither sends input. Its shortcuts are save, save-as, select-all, undo, redo and find; its keys are the published navigation keys. Foreground remains separately approved. Desktop actions are always foreground after explicit visual approval.

Every action consumes its observation. Always observe again before the next action. Out-of-bounds coordinates, changed display geometry or changed keyboard focus refuse. Other monitors are not included. A popup on the approved primary desktop remains inside visual scope; a window-mode popup outside the exact window grant needs new approval.

`verified` confirms a driver effect, not overall task completion. `delivered-unverified` requires fresh image/readback to verify the effect. `refused` reports a typed allowlisted reason without raw content. `outcome-unknown` forbids blind replay. `operation.status` places operationId at the gateway level, not inside params. Resume requires the person's local Resume control and fresh observation. Close with `session.close` on completion/cancel; connector EOF also revokes.

On Windows and macOS the top bar presents Yes and No. The request expires after 60 seconds. Yes approves the displayed targets, destination and permissions for 15 minutes. The runtime shows focus access when `foreground: true` is requested for windows, or launch and forced termination when `applicationControl: true` is requested for desktop scope. A previously saved matching desktop grant may still return `standingGrant: "used"`. Stop or `dsphere-desktop always-allow off` revokes it. Never use desktop input to approve a request or bypass takeover.


When the catalog advertises `observe.waitForForegroundMs`, desktop observations
may set that optional integer to 0–3000 (default 0), within the connected catalog's
advertised maximum. During an expected transition,
this lets the component recheck live foreground identity before acquisition when
identity is unknown. Known foreground skips the wait. Window scope rejects a
nonzero value with `READINESS_DESKTOP_ONLY`; invalid ranges/types refuse. Older
builds must not receive an unadvertised option.

`evidence.readinessHint.foreground` is `identified` or `unavailable`, with
`actionable:false`. It describes scheduling evidence only, never task readiness
or input permission. `timing.readiness` reports `waitMs`, `contextChecks` and
`budgetExpired`. Budget expiry still returns a new screenshot and bounded AX
through normal observation validation; no stale image or target is reused.
The wait, platform query and acquisition all count in the client deadline.
Reserve acquisition time when setting the wait budget. Pause/Stop, scope,
revocation and fresh-observation requirements remain unchanged.


Action receipts may include numeric `timing` diagnostics: `prepareMs` contains
`contextMs`, `validationMs` and `dispatchJournalMs`; `completionMs` contains
`completionJournalMs`. `driverRpcMs` includes the driver's response/effect wait,
not just dispatch. `totalMs` covers native action handling. Do not add nested
stages to their parent again or treat a timing as effect proof. Early refusals
may omit timing. These diagnostics are returned only to the owning client and
are never journaled or sent to the backend.


macOS keyboard receipts may also include closed numeric `driverTiming`:
`toolMs` includes `deliveryMs` and `windowReportMs`; `deliveryMs` includes
`effectPollMs` (only the existing key/text completion oracle reads and waits).
This is not complete coverage of all AX checks or pure dispatch time. Other
routes omit it. Driver RPC minus tool time is only an aggregate residual.
Neither diagnostics nor a window report can replace effect verification.

Instrumented macOS desktop observations may include optional numeric
`timing.captureStages`, projected from the driver's closed capture diagnostics.
`toolMs` contains overlay-aware `captureMs`, capture-binding `bindingMs` and
`base64Ms`; it excludes transport serialization after the driver returns.
`nativeAttemptMs` is inside capture time, including a failed or timed-out native
attempt before fallback. Successful `backend:"screencapturekit"` includes nested
`nativeStages` (`contentQueryMs`, `planMs`, `captureImageMs`, `rgbaMs`, `pngMs`).
Successful `backend:"screencapture"` instead includes `fallbackMs`; it omits
partial native stages. Other platforms, errors and older drivers omit this
diagnostic. Absence never means zero cost. Nested or parallel spans must not be
added to their parents as sequential time.

`timing.preContextMs` and `postContextMs` measure the existing independent
desktop identity checks around acquisition. `parallelAcquisitionWallMs` measures
the wall time of the concurrent capture/accessibility acquisition, including
scheduling; compare it with, rather than add it to, the individual branch times.
These timings go only to the owning client, never the journal or backend. They
do not change permissions, capture resolution, validation, deadlines or outcomes.

macOS may also return `preContextStages` and `postContextStages` inside that
timing object. Each has `schemaVersion:1`, `requestUs`, `otherUs`, and six fixed
`stages`: `secureContext`, `display`, `windows`, `foreground`, `identity`, and
`protected`. Each stage reports `calls`, `inclusiveUs`, and `selfUs`. Nested
inclusive times overlap; only self times plus other time partition the helper
request. Nanoseconds are accumulated before conversion to integer microseconds,
so the six stages plus other can trail request time by up to six microseconds.
Helper framing, serialization and transport are outside `requestUs`, but remain
inside the outer context timer. Missing or malformed optional metadata is
omitted without changing results. Windows and older helpers omit these stages;
absence is not zero cost. Neither context check is removed or reused.

Text input remains limited to 4096 UTF-8 bytes, with no NUL characters. Long
payloads use a bounded execution allowance up to 120 seconds; the connector
allows up to 128 seconds for the corresponding response. Allow at least that
long at the external client boundary instead of imposing a 20-second timeout
on long typing. This does not change input pacing or guarantee completion under
every provider/load. Stop, takeover, focus changes, disconnect and expiry still
interrupt execution. A timeout or partial result requires fresh inspection and
must never trigger automatic retyping. Ordinary actions retain their existing
deadline, and every completed text action still requires fresh effect evidence.


## Application lifecycle

Desktop consent has a separate, initially unchecked application-control checkbox. Window-only consent cannot launch another application or terminate a whole process. With lifecycle consent, `application.list {}` returns a fresh `observationId` and local application labels with opaque `process` handles. No arbitrary PID is accepted. Every list invalidates prior handles; UI observations and lifecycle dispatch also require their own fresh admission evidence.

Use a unique gateway `operationId` with `application.launch {observationId, path}`. `path` must be a known existing absolute `.app` bundle on macOS or `.exe` on Windows. Arguments, URL launch, names, AUMIDs and shell strings are unsupported. The result separately reports `processRunning` and `windowReady`; neither grants a new window-only session authority. A reused existing instance is not proof that the agent owns it.

`application.kill {observationId, process, force:true}` force-terminates exactly the freshly observed instance and can discard unsaved changes. It is not polite close, and never automatically follows a failed close. The executable and process creation time are revalidated, including a driver-side birth-time guard. System/control surfaces and the runtime's process ancestry are excluded. Actual exit must be observed before `verified`; a successful signal alone is insufficient. Unknown results and lost replies are never automatically retried. Inspect `operation.status` and obtain a fresh application inventory instead.

The lifecycle adapter uses a separate bounded driver manifest for each exact app or process, with at most 32 such drivers per session. They participate in Stop, takeover and expiry. On Windows, OS job membership may end newly launched child processes when the controlling session stops; native Windows lifecycle qualification remains pending. No lifetime or persistence beyond session closure is promised. Runtime receipts, operation journals and backend diagnostics do not include raw executable paths or driver payloads.
