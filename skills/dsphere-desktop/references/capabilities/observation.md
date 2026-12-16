# Observation and evidence

See [combined action and readback](../capability-discovery.md#combined-action-and-readback) for the optional direct connector contract. Example invoke arguments after a complete controls observation follow.

```json
{"method":"act","sessionId":"<session>","operationId":"<new>","params":{"action":"click","observationId":"<current>","candidate":"<current-control>","readback":"controls"}}
```

When the catalog advertises `observe.foregroundContinuity`, desktop evidence includes `foregroundKnown` and `sameForeground`. The second flag requires consecutive successful observations with the same identified foreground window, process lifetime and display geometry. Both flags are advisory. The runtime revalidates the recipient before input. A foreground switch during capture returns the image with `foregroundKnown: false`, no elements and no candidates instead of refusing; observe again before a click or key.

`observe` takes `{target: "returned opaque target ID", includeScreenshot?: boolean, region?: {x, y, width, height}}` and returns an observationId and `validForMs` (60000): an action citing it after that is refused with `OBSERVATION_EXPIRED`; one citing an observation that is no longer the latest, or was consumed by an action, is refused with `OBSERVATION_STALE`. Desktop scope defaults to a primary-display PNG MCP image block plus foreground-window accessibility `elements` and `cursorPosition {x, y}` (in the returned image's pixels when inside the frame). Passing `region {x, y, width, height}` (in desktop image pixels, at least 16×16) returns a full-resolution PNG crop (`coordinateSpace: "region-pixels"`) so small UI controls can be inspected and clicked directly without manual rescaling. Each element has an opaque `candidate`, role, label, safe value, supported actions, enabled/selected state when known and `frame {x,y,w,h}` in pixels of the returned image. `accessibility` reports source, status (`complete`, `partial`, `unavailable`, `timeout`), complete flag, element count, elapsed milliseconds and `recommendedTargeting: "coordinates"` when no actionable controls are exposed. On macOS, window-scope captures also composite same-app transient popups/menus intersecting the window, and the accessibility walk inspects open `AXMenu`/`AXPopover` surfaces. At most 256 controls, depth 25, 500 ms traversal and 2 seconds enrichment; a screen with more controls keeps the first 256 and reports `partial`. Absence of controls does not mean absence on screen. On Windows, a Chromium page that only MSAA exposes is read through MSAA; password fields are never candidates and their values are never read. UIA failure never invalidates an otherwise valid screenshot. Consume the image, not base64 text. Coordinates are pixels of the returned image (long edge at most 1366, with `scale`, `displayWidth` and `displayHeight`); the runtime maps them to the display. Never scale them yourself. Window-scope coordinate clicks use the window screenshot released with the same observation. Window mode retains bounded candidates and conservative optional images; a window with more than 256 controls keeps the first 256 with `elementsTruncated: true`, `complete: false` and no image (a `controls`-narrowed read still refuses `OBSERVATION_TOO_LARGE`).

Every action consumes its observation. Always observe again before the next action. Out-of-bounds coordinates, changed display geometry or changed keyboard focus refuse. Other monitors are not included. A popup on the approved primary desktop remains inside visual scope; a window-mode popup outside the exact window grant needs new approval.

`verified` confirms a driver effect, not overall task completion. `delivered-unverified` requires fresh image/readback to verify the effect. `refused` reports a typed allowlisted reason without raw content. `outcome-unknown` forbids blind replay. `operation.status` places operationId at the gateway level, not inside params. Resume requires the person's local Resume control and fresh observation. Close with `session.close` on completion/cancel; connector EOF also revokes.

## Fast Mode readback

On the direct connector, check `fastReadback.version:1` before observing. After an immediately preceding control or image-free window observation in a [fast session](session.md#fast-mode), `act` automatically returns one fresh observation when delivery permits. No image is requested automatically. For a necessary visual check, start with an approved desktop image and explicitly request `readback:"visual"`. Direct API, folder, terminal and application operations retain their [ordinary readback rules](../capability-discovery.md#combined-action-and-readback).

For a delayed change, add integer `waitForChangeMs` (1–1000) to `act` on the same complete controls, window or visual route. Use actual current IDs. For example, after inspecting a unique enabled control:

```json
{"method":"act","sessionId":"session-id","operationId":"unique-operation-id","params":{"observationId":"latest-observation","action":"click","candidate":"current-control","waitForChangeMs":500}}
```

The initial read is immediate. At most three observations start at least 100 ms apart, ending on change, interruption, error or budget exhaustion. The budget controls additional starts. A read already in progress retains its normal deadline. There is no background watcher. Only the latest evidence is returned at `result.readback.result`. For waits, `result.readback.change` contains `detected`, `observations` and `hintOnly:true`. A different control value or image can be unrelated to the action. Verify the requested outcome independently.

Inspect the original operation receipt even on a failed readback. If delivery is uncertain, inspect status and fresh evidence without repeating input. `RECONCILIATION_REQUIRED` blocks further input in that fast session. Close the session once the result is reported.

## Waiting for the foreground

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

[Detailed timing fields](../guidance/timing.md) · [Readiness](../readiness.md)

[Capability index](../capability-index.md)
