# Observation and input timing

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

`timing.driverRecoveryMs` appears only when this observation first replaced a
driver that had failed or exited. The session, its targets and its expiry are
unchanged. An action lost with the old driver keeps its recorded outcome, and is
never sent again.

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

[Observation and evidence](../capabilities/observation.md)
