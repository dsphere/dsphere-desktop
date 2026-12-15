# Application launch and lifecycle

For a named launch, use the application route in [discovery](../capability-discovery.md#api-first-desktop-tasks). On macOS, `permissions.open` opens a missing permission pane only when advertised. The person controls each switch. See [Mac setup](../setup-macos.en.md#5-accessibility-screen-recording-and-gatekeeper).

Use the [utility request and consent rules](../guidance/utility.md). See the [command contract](../contracts/application.json) for exact field names, types and input counts.

|Operation|Required command fields|Inputs|Output|
|---|---|---|---|
| `app-responsive` | — | 0 | — |

Desktop consent has a separate, initially unchecked application-control checkbox. Window-only consent cannot launch another application or terminate a whole process. With lifecycle consent, `application.list {}` returns a fresh `observationId` and local application labels with opaque `process` handles. No arbitrary PID is accepted. Every list invalidates prior handles; UI observations and lifecycle dispatch also require their own fresh admission evidence.

Use a unique gateway `operationId` with `application.launch {observationId, path}`. `path` must be a known existing absolute `.app` bundle on macOS or `.exe` on Windows. Arguments, URL launch, names, AUMIDs and shell strings are unsupported. The result separately reports `processRunning` and `windowReady`; neither grants a new window-only session authority. A reused existing instance is not proof that the agent owns it.

`application.kill {observationId, process, force:true}` force-terminates exactly the freshly observed instance and can discard unsaved changes. It is not polite close, and never automatically follows a failed close. The executable and process creation time are revalidated, including a driver-side birth-time guard. System/control surfaces and the runtime's process ancestry are excluded. Actual exit must be observed before `verified`; a successful signal alone is insufficient. Unknown results and lost replies are never automatically retried. Inspect `operation.status` and obtain a fresh application inventory instead.

The lifecycle adapter uses a separate bounded driver manifest for each exact app or process, with at most 32 such drivers per session. They participate in Stop, takeover and expiry. On Windows, OS job membership may end newly launched child processes when the controlling session stops; native Windows lifecycle qualification remains pending. No lifetime or persistence beyond session closure is promised. Runtime receipts, operation journals and backend diagnostics do not include raw executable paths or driver payloads.

## Check the foreground application

Example `request`

```json
{"command":{"operation":"app-responsive"}}
```

A responsive process can still be showing a modal dialog. Verify its current state before input.

[Capability index](../capability-index.md)
