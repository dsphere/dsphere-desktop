# Windows operation and timing practice

Use DSphere Desktop for native Windows tasks, including application launch and close.
All browser automation belongs to DSphere Agent and DSphere Browser.
Read the connected catalog: installed builds may lag source capabilities.

## Pilot pauses and recovery

The catalog shows what was built. Check the selected native method's
`executeAvailable` and the inspected Excel range's `replaceAvailable`.
When present, `enabledWriteProofs` describes the Excel proof levels enabled
by policy. Never lower proof or try a different route after a refusal.
On `CAPABILITY_PAUSED` or `PILOT_STATE_UNAVAILABLE`, stop dependent work
and report the reason. Only a local operator manages rollout. A paused Word,
PowerPoint or Excel feature also stops input in that application, but not in
others. Never use another application to reach the paused one.

On `RECONCILIATION_REQUIRED`, partial or unknown delivery, keep the original
operation ID, reacquire local consent if necessary and inspect the same
resource. Use `operation.status` and the matching read-only reconciliation
method. For schema 4 replay use `workflow.reconcile` with the same run and
inputs. If the installed build cannot reconcile, preserve the pending state
for a compatible pilot. Never substitute generic input, browser automation
or a fresh operation ID.

## Native control development pilot

When the connected catalog advertises `nativePilot`, use local window consent.
This restricted profile excludes desktop-wide capture and application lifecycle
actions. Discover control IDs with `native.controls`, probe the requested
`set-field` or `change-zoom` operation, then bind it with `native.inspect`.
Use the returned observation, resource and revision with `native.execute`.
The runtime chooses UIA, Win32 or a confirmed foreground click on an exact
learned zoom control. Reject ambiguous scopes. A zoom result needs a fresh
percentage indicator. On an uncertain outcome, inspect and use
`native.reconcile` with the original operation ID. Never switch providers
manually or replay a click. Keep browser work outside Desktop.

On a window shared with a web view, use only the unique `parentId` of a
separate, disjoint native child dialog and the scoped Win32 Edit route.
Stop on overlap or uncertain ownership. Never request whole-window
capture, keyboard input or visual fallback on that window.

## Separate Java and SAP development pilots

Use only operations advertised by the connected catalog on a qualified
test installation. Never activate a bridge, change scripting settings,
launch an application or use input to work around a refusal.

- For Java `select-item`, inspect the exact `list` and `item` in `scope`.
  Use the same item as the execution value with the fresh binding and
  local approval. Stop if the identity is ambiguous. Reconcile an uncertain
  result with the original operation ID.
- For SAP `read-sap-field`, supply the approved `connection`, `session`,
  `system`, `client`, `transaction` and `field` in `scope`. Request
  `includeValue` only for the intended read through `native.inspect`.
  Stop on any context change. There is no execution or submit step.

## Built-in Office operations

Standard Windows x64 and macOS arm64 builds include Office. See [Mac prerequisites](capability-discovery.md#api-first-desktop-tasks). Check the connected catalog for
`office.version == 1` before using it. Request local window consent
without a provider. Only use disposable test documents. Probe `read-text` or
`replace-text` and inspect with `office.text.inspect`. Supply the approved
`target`, `proof: "live"` and `location` such as `{"paragraph":2}` for Word
or `{"slide":1,"shapeId":3}` for PowerPoint. Request `includeValues` only
for an authorized read. Do not guess shape IDs. If the request requires a
saved result, the text adapter cannot fulfill it.

For an available replacement, use `office.text.replace` with a fresh operation
ID, the returned target, observationId, resource and revision, the same proof
and one literal text value in `values` such as `[["New title"]]`. The person
confirms the change. Report verified text as unsaved. For an uncertain result,
inspect again and use `office.text.reconcile` with the original ID and fresh
binding only. Never send paths, macros, raw COM commands or a follow-up Save.

## Excel operations

Check that the runtime advertises `excelPilot`. Use disposable workbooks during qualification. Request
local window consent and inspect the exact sheet and rectangle with
`excel.range.inspect`. Preserve the requested proof level. A verified live edit
can still be unsaved. Report a saved change only when persisted proof succeeds.
If the result is partial or unknown, stop and use the original operation ID
with fresh evidence and `excel.range.reconcile`. Never repeat the edit or
substitute a keyboard shortcut, screenshot or browser action.

If inspection returns `DISCOVERY_TIMEOUT` or `PROOF_UNAVAILABLE`, it has
supplied no fresh range proof. Stop dependent steps. A failed verifier
after Save can leave a persisted edit with a partial receipt. Keep the
operation ID even if the file appears saved. Only a fresh reconciliation
can resolve that receipt.

## Application and Explorer operations

The Excel-only pilot proposes eligible Excel windows only. Verify the exact workbook shown on the top bar before choosing Yes.
Isolated pilot builds disable desktop-wide access and application lifecycle
operations. Standard builds retain these controls. Live Office operations
always require local window consent without a provider.

When the catalog advertises `workflows.schema4.savedSequences`, save reviewed
episode references with `workflow.save`. Each step has `kind`, `workflow`,
a unique `input` key and an optional `dangerous` flag. Read the program with
`workflow.get` and progress with `workflow.status`. Supply schema version 4,
version 1, the workflow ID and an approved target. Status also needs the run
ID. Run one step per call with the returned `nextStep` and the full typed
`resourceInputs` map. Native inputs contain `query` and `value`. Excel inputs
contain `sheet`, `address` and `values`. A new window needs its own approval.
Reconcile a paused step before continuing. Never use a title match for repair.

Prefer advertised application lifecycle control when explicitly granted. A
process-running result is not a ready window. Observe before operating it.
Without that capability, use the visual Windows launcher; Win+E is a useful
Explorer-specific route. After an unknown launch, inspect for existing windows
before choosing another route; never blindly repeat a launch.

For Explorer, use current UIA candidates for named folders and menu items.
Use Ctrl+L for navigation only after confirming Explorer focus, then verify the
typed path before Enter. Ctrl+Shift+N creates a folder; F2 renames the selected
item. Check the selected filename portion so an extension is not duplicated.
Copy with Ctrl+C/Ctrl+V; move with Ctrl+X/Ctrl+V. Verify both source and destination.
Delete and Undo tests must use task-owned files. Close the test window through
its UI; killing explorer.exe can terminate the shared Windows shell.

Use a fresh post-action response as the next precondition through ClientState.
Keep its screenshot, IDs and controls together. Do not re-discover capabilities,
re-read an unchanged screen, or persist/reload raw UI JSON between every step.
Partial UIA is not an empty screen. If screenshot and UIA show a transition,
take a bounded fresh observation instead of repeating the input.

On the desktop, includeScreenshot:false returns controls without an image, like
purpose:"controls". Coordinate actions need an observation with an image.
Do not resize images and feed scaled coordinates back into native-pixel input.

## Measure the next live run

Use `scripts/operation_timing.py` around the actual serial transport calls:

```python
timing = OperationTiming()
receipt = timing.call('action', lambda: h.tool('act', params, operation))
action_measurement = dict(timing.last)
wire = timing.call('observation', lambda: h.tool('observe', {'target': target}))
observation_measurement = dict(timing.last)
# Inspect receipt and the whole observation before deciding the next action.
```

`callMs` is client transport wall time, not native dispatch time. `gapBeforeMs`
is caller reasoning, inspection and scheduling time. `transportReturned` means
only that the call returned; refusals and unknown outcomes may return normally.
Neither field proves input or task success. Keep native stage timings separately;
do not add nested stages together. The helper retains only the last numeric
measurement and closed phase labels, never task arguments, results or errors.
It does not retry, grant consent, persist telemetry, or drive applications.

Compare the same task, screen geometry, package/Driver revision and completion
checks. Report startup separately from steady operation, include refusals and
unknown outcomes, and distinguish live planning from saved replay. Do not derive
RPC duration from completion-only audit timestamps or claim a speedup without a
paired live measurement.

## Source study and adoption boundaries

Studied the local `D:/Projects/Windows-MCP-main` source (MIT, copyright 2025
JEOMON GEORGE), particularly `tree/cache_utils.py`, `tree/budget.py`,
`tools/_snapshot_helpers.py`, `tools/app.py`, `tools/multi.py`, and
`tests/test_dxcam_fresh_frame.py`. This guide and timing helper are independently
written; no upstream source is copied.

- UIA property caching and bounded traversal: already present in DSphere's
  Windows Driver; keep them rather than introduce a second UIA stack.
- Stage profiling: adopted in the client helper to separate call cost from gaps.
- Explicit application control: already present in current DSphere source;
  select it only when the connected build advertises it and consent permits it.
- Grouped candidate input: implemented by `scripts/checked_actions.py`. Each
  step resolves a unique enabled control from the latest whole observation,
  dispatches once, and checks an explicit changed value/selection after a fresh
  read. Ambiguity, already-present effects, refusal, unknown outcome and missing
  readback stop the batch. At most 20 steps and a 60-second between-call budget;
  transport deadlines still bound individual calls. No coordinate batches.
- Compact screenshots and regional capture: useful future
  candidates, not implemented here. They need explicit coordinate/scope and
  per-step freshness contracts rather than blind coordinate batches.
- Fresh-frame capture: useful diagnostic lead for transition screenshots, not
  evidence that DSphere has the same DXGI cache defect. Qualify before changing
  the capture backend.

The upstream README's 0.2–0.5-second figure is not a comparative benchmark.
Grouped execution removes external planning gaps for previously reviewed,
deterministic form steps. It does not change native input dispatch speed.

## Grouped executor

Use a bound ClientState with a fresh initial observation and the existing
DSphere transport. A plan is local task data, not an MCP capability or consent:

```python
plan = [{
    'selector': {'role': 'Edit', 'label': 'Message'},
    'action': 'type', 'text': 'owned test value',
    'expect': {'value': 'owned test value'},
}]
result = run_checked_actions(state, target, plan, h.tool)
```

`type` requires advertised `set_value`; `click` requires an explicit changed
value/selection expectation. Use only unambiguous, previously inspected forms.
This is not an arbitrary task planner or saved semantic workflow. A label match
alone cannot establish the intended task context: the caller must first inspect
the approved target. The server still validates observation, candidate, focus,
display, session, consent and takeover for every action. Do not automatically
restart a stopped batch. Its returned lastReadback is local UI content; only
closed codes, counts and numeric timings belong in persistent test summaries.

Run the opt-in native trial with `tests/native_checked_actions_live.py` from the
desktop component, supplying `--allow-desktop`, packaged `--exe`, private local
`--issuer`, and a new `--output` directory. It creates an owned form, asks for
native consent, and uses DSphere for launch/input/termination. `--inspect-focus`
lets the operator inspect a DSphere image and supply one DSphere focus click.
Use a Driver built from matching lifecycle source; the older Explorer-learning
candidate predates the process-birth guard and cannot certify force termination.
