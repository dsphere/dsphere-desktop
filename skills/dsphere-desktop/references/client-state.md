# External-client state

Keep one selected runtime and one latest complete response per serial task.
Reuse capabilities and key/action schemas while connection epoch, connector
version, runtime version, instance and generation stay unchanged. Do not repeat
instance discovery or capability reads between ordinary steps on a healthy bound
connection. Dynamic entitlement, consent, permissions and liveness are never
cached as authority; the runtime checks them on every call.

On any transport error/disconnect, explicit instance selection, reconnect or
version/generation change, clear the old cache and evidence before proceeding.
Fetch fresh runtime status and capabilities after reconnect. A connector stays
bound to its selected instance; changing instances requires the normal new
connection/selection flow, never guessing another instance after a refusal.

For desktop clients, the optional [ClientState helper](../scripts/client_state.py)
holds stable metadata and one whole MCP observation (the image and its associated
structured result together). It has no transport, planner, input or retry logic.
Use it only serially; selected-window clients should follow the same lifecycle
rules with their modality-specific response contract.

1. Call `update_runtime(fresh_status, connection=epoch, connector_version=version)`.
   If it returns true, fetch the advertised catalog and call `set_capabilities`.
   Consume its key/action/shortcut schemas instead of transcribing key aliases.
2. After native session approval, pass the returned session result to
   `bind_session`. Before each read, obtain `ticket = begin_read(target)` and
   pass the resulting **whole** MCP tool result to `accept_read(ticket, wire)`.
   The ticket correlates replies; it grants no authority and cannot authenticate
   a response fabricated by the caller.
3. Decide from `peek()`'s image and decoded evidence together. Before attempting
   input, call `take_for_action()`, which consumes that precondition immediately.
   Use its observation ID/candidate and a new operation ID in the existing action
   call. A refused, failed or uncertain call leaves no reusable precondition.
4. Obtain and accept one fresh post-action observation. Verify the actual effect.
   Reuse this entire response for the next decision; do not immediately request
   another identical pre-action read when no intervening change occurred.
5. On user input/takeover, focus/display changes, session events, uncertain gaps
   or other evidence-invalidating events, call `invalidate_evidence()` and read
   fresh before planning input. On transport error call `disconnect()` even if
   a later reconnect reaches the same instance. Never retry uncertain input.

For a desktop controls query use `accept_read(ticket, wire, mode='controls')`. This accepts a controls result with no image. Visual mode still requires a PNG. For [combined actions](capability-discovery.md#combined-action-and-readback), consume the previous evidence, begin the new ticket **before** invoking the action and supply `operation` and `previous` to `accept_read` with the entire response. The checked-actions helper does this automatically when advertised. It stops on unproven identity, truncated fields, an interrupted read or an expired budget. A timing with `includesObservation:true` covers the whole call.

The helper stores volatile local content and performs no telemetry or persistence.
It checks response shape/correlation, not screenshot truth or OS freshness.
Server admission and observation-token checks remain authoritative; the caller
must still handle all refusals and verify effects. Do not retain a second set of
IDs/candidates in a closure or rebuild a response from separately saved pieces.
