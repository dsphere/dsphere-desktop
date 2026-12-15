# Observation and evidence

See [combined action and readback](../capability-discovery.md#combined-action-and-readback) for the optional direct connector contract. Example invoke arguments after a complete controls observation follow.

```json
{"method":"act","sessionId":"<session>","operationId":"<new>","params":{"action":"click","observationId":"<current>","candidate":"<current-control>","readback":"controls"}}
```

When the catalog advertises `observe.foregroundContinuity`, desktop evidence includes `foregroundKnown` and `sameForeground`. The second flag requires consecutive successful observations with the same identified foreground window, process lifetime and display geometry. Both flags are advisory. The runtime revalidates the recipient before input.

`observe` takes `{target: "returned opaque target ID", includeScreenshot?: boolean}` and returns an observationId and `validForMs` (60000): an action citing it after that is refused with `OBSERVATION_EXPIRED`; one citing an observation that is no longer the latest, or was consumed by an action, is refused with `OBSERVATION_STALE`. Desktop scope defaults to a primary-display PNG MCP image block plus foreground-window accessibility `elements`. Each element has an opaque `candidate`, role, label, safe value, supported actions, enabled/selected state when known and physical screen `frame {x,y,w,h}`. `accessibility` reports source, status (`complete`, `partial`, `unavailable`, `timeout`), complete flag, element count and elapsed milliseconds. At most 256 controls, depth 25, 500 ms traversal and 2 seconds enrichment; a screen with more controls keeps the first 256 and reports `partial`. Absence of controls does not mean absence on screen. On Windows, a Chromium page that only MSAA exposes is read through MSAA; password fields are never candidates and their values are never read. UIA failure never invalidates an otherwise valid screenshot. Consume the image, not base64 text. Coordinates use its native width/height; no client scaling. Window mode retains bounded candidates and conservative optional images; a window with more than 256 controls keeps the first 256 with `elementsTruncated: true`, `complete: false` and no image (a `controls`-narrowed read still refuses `OBSERVATION_TOO_LARGE`).

Every action consumes its observation. Always observe again before the next action. Out-of-bounds coordinates, changed display geometry or changed keyboard focus refuse. Other monitors are not included. A popup on the approved primary desktop remains inside visual scope; a window-mode popup outside the exact window grant needs new approval.

`verified` confirms a driver effect, not overall task completion. `delivered-unverified` requires fresh image/readback to verify the effect. `refused` reports a typed allowlisted reason without raw content. `outcome-unknown` forbids blind replay. `operation.status` places operationId at the gateway level, not inside params. Resume requires the person's local Resume control and fresh observation. Close with `session.close` on completion/cancel; connector EOF also revokes.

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
