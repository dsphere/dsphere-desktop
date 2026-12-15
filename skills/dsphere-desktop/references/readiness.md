# Transition readiness for external clients

On macOS, when the catalog advertises `observe.waitForForegroundMs.controlsInitialDefault`, a desktop `purpose: "controls"` read can wait up to 200 ms for an initially unknown foreground. A known window proceeds immediately. Set `waitForForegroundMs: 0` for an immediate check. This default only resolves the initial identity. A gap or discarded read breaks `sameForeground` even if the original window returns. Stop dependent actions and verify the target afresh. Never act on an unknown foreground.

For a pending foreground change on desktop, set `waitForForegroundMs` (up to 3000) on a purpose-based observation. Within the wait budget the runtime may discard up to two reads if the foreground window changed on the same display. It never resends an action. On Windows, `wait-for-element` and `wait-for-window` subscribe to structure changes and query one exact label. Require a unique match, then observe afresh before acting.

After an action, take one immediate full observation and check the intended
postcondition. A delivered receipt or an elapsed delay is not readiness. Use
fresh image/control evidence; partial AX can still prove the condition. A
missing AX tree does not invalidate the image or force a retry if visual evidence
already suffices. Never require the entire desktop or screenshot to stop changing.

For a known pending transition, allow one immediate fresh retry. If still
pending, yield after each two pending reads for one measured read duration,
bounded to 10–500 ms, then return to immediate reads. This limits continuous
polling while bounding detection delay. Reset this timing state for each
transition. Use a monotonic task-specific deadline (10 seconds
for the measured launch task); include all waits in elapsed time. Stop at the
deadline, on cancellation/takeover, or on a refusal requiring replanning. Never
replay input while waiting, including an uncertain Close.

Python client integrations can import `wait_for_ready` from
[`../scripts/readiness.py`](../scripts/readiness.py). It is transport-independent:
`observe(remaining_seconds)` makes exactly one existing MCP observation request
with that timeout and raises for non-retryable refusals. `is_ready(result)` is the
caller's evidence-based predicate. Return the latest complete result to the next
decision; do not capture it in a stale closure. Provide the client's cancellation
event; its `wait` is interruptible. The helper owns no session, sends no input,
starts no runtime and performs no label/selector matching. It adds no desktop
capability or alternate access route.

The adapter must handle MCP errors before evaluating readiness, and retain
images/control evidence locally. `DESKTOP_CHANGED` may justify a fresh read
within the same deadline; permission/session/protection refusals must propagate.
Transport cancellation of an already in-flight read remains the adapter's
responsibility; the helper checks cancellation/deadline before and after reads
and never accepts a late result. Native admission remains authoritative even
while the client waits. Other clients can follow the same timing policy without
running Python. This is client orchestration, not reduced component RPC latency.


On builds advertising `observe.waitForForegroundMs`, an expected foreground
transition can use that bounded native option instead of client sleeps. It
rechecks identity only while unknown and then acquires fresh full evidence.
Use the advertised maximum, never a hard-coded assumption: current builds
allow up to 3000 ms (default zero), while older builds allow only 1000 ms.
Reserve at least three seconds for acquisition within the overall transition
deadline; a longer optional foreground budget is useful only while a launch or
switch is expected. Known foreground never waits for this budget.
Keep the overall deadline, reserve time for acquisition, and read the returned
hint as advisory: only the actual image/control postcondition establishes
readiness. A known foreground with an unresponsive AX provider does not trigger
this wait; use its existing typed timeout and fresh-image recovery path.
