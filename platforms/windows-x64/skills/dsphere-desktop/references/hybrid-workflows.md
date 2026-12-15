# Saved browser and desktop workflow handoffs

Use [HybridRun](../scripts/hybrid_workflow.py) from a local Python client with
two independently bound MCP connections. The browser connection requires
the dsphere-agent skill and Extension. The desktop connection requires
dsphere-desktop with workflow.advance. Check both catalogs and the specific
instances before starting. No connector, account or approval is supplied by
this helper. Use a private per-user directory and the host's own secret
storage for a random key of at least 32 bytes.

## Plan

Use 2–20 alternating legs. For each browser leg inspect the saved workflow
and writable input IDs through the Extension. For each desktop leg use an
existing, immutable version and its exact required parameter names. Review
the entire plan and the intended effects with the person. The mapping goes
from an owner's field ID or parameter name to a user-supplied value key.
Only explicitly mapped, non-secret text is supported. Browser workflow
inputs can be processed by the browser service. Do not map desktop
evidence or credentials into them. No automatic extraction from either owner.

```python
from hybrid_workflow import HybridRun

steps = [
    dict(owner="browser", workflow=browser_workflow_id,
         version=definition_version, map={writable_field_id: "city"}),
    dict(owner="desktop", workflow=desktop_workflow_id,
         version=desktop_version, map={"field1": "recipient"}),
]
bindings = dict(steps=steps, values={"city": city, "recipient": recipient},
                instances={"browser": browser_instance, "desktop": desktop_instance},
                key=private_key, browser=browser_call_tool, desktop=desktop_call_tool)
run = HybridRun(private_journal_path, **bindings)
```

Each synchronous callback receives a tool name and its argument dictionary,
uses the existing authenticated connection and enforces its normal deadline.
Return a decoded ToolOutput or the MCP result dictionary whose first text
item contains it. Desktop uses `ok/result` and browser uses `ok/data/data`.
Do not log arguments, results, keys or tokens.

## Drive and recover

Read `run.status()` first. A new journal starts in `ready`. Each
`run.advance(authorized=True)` performs at most one authorized transition.
Set that flag only within the scope of an actual user request. It cannot
answer native prompts. The owner remains authoritative.

|State|Action|
|---|---|
|ready|Advance one desktop step or start one browser execution. Keep the same plan, bindings, instances and key.|
|waiting|Use `run.inspect()` on the original browser connection at a reasonable interval. A paused execution stays with the browser. A partial or degraded result blocks the next leg.|
|closing|Advance once to release the desktop session before the next owner. Check for a confirmed close.|
|sending or unknown|Use `run.inspect()` only. Never resubmit the mutation. A lost browser start without an execution ID remains unknown. For uncertain desktop input follow the [reconciliation guide](workflows.md) on the original run.|
|blocked, releasing, cancelling or cancel-unknown|Stop dispatch. Inspect the active owner and resolve any pending session or stop there. A lost close receipt cannot grant the next leg.|
|stopped or completed|Terminal. No more dispatch.|

Call `run.cancel()` to fence future legs and request stop for the active
owner. An unconfirmed stop or delivery stays uncertain. Use each owner's
emergency stop during an in-flight call. Call `run.close()` to close the
journal. Closing a journal alone leaves the owner's session unchanged.

For recovery instantiate `HybridRun(private_journal_path, resume=True, **bindings)`.
Keep the private journal and key separate. Reconnect to the same instances.
A fresh approved desktop session can be supplied as `desktop_session` for
status inspection. If the browser connector changed, supply the original
ownership token as `browser_token` for the waiting execution. The caller
can retain `run.token` separately in secure storage. The journal never stores
these credentials. Use one serial client per run and protect the journal
against replacement or rollback.

The Extension reports a definition version on read but its run request has
no atomic version condition. The client compares the version before dispatch
and after completion. A missing or differing version prevents handoff. Avoid
concurrent edits. This check cannot undo a browser action during a revision
race. Desktop calls pin the version on every step.
