# Choosing a desktop operation

Read the connected catalog first. Gateways accept method, optional instance, sessionId, operationId, and params. Metadata discovery never starts a runtime. Select an explicit instance on the first gateway call if necessary.

Use `dsdesktop_list_instances` and `dsdesktop_get_runtime_status` to identify the connection. Check `dsdesktop_list_capabilities` for methods, actions, scopes, policies and limits. A build, platform or account can expose a subset of the [index](capability-index.md). Never infer permission from a reference.

## API-first desktop tasks

Use the system or app API for the requested effect. On Windows x64 or macOS arm64 when `observe.apiFirst` is true, select one row before requesting UI evidence. The first four desktop routes below return an observation ID without a PNG. They do not authorize pointer coordinates. Send the actual opaque target ID with each observation.

| Task | First request | Verification |
|---|---|---|
| Files, new documents, clipboard, system services | `observe {target, purpose:"utility"}` | Use the returned ID once for `act` with `action:"utility"`. Check the receipt and requested output. |
| Open a named app | `observe {target, purpose:"application"}` | Invoke `application.open` with the exact installed GUI executable name on Windows or bundle name on macOS, omitting .exe or .app, and a new operation ID. Observe again with the same purpose and require `namedApplication:true` before any input. |
| Foreground folder | `observe {target, surface:"explorer"}` | Use the returned folder and item IDs. Reobserve after each operation. |
| Active terminal | `observe {target, surface:"terminal"}` | Verify the visible text and idle prompt. Submission alone cannot prove execution. |
| Live Office | Local `windows` consent, then `engine.probe` and the matching inspection | Use the inspection's resource, revision, observation ID and target. Verify the requested proof level. |

Use `purpose:"controls"` only for a UI task or when there is no suitable API. A cleanly unsupported folder or terminal inspection already returns controls with `surface.method:"ui-automation"`. Use the current candidate and wait for readback. If more evidence is needed before dispatch, request a fresh `observe {target,includeScreenshot:true}` without a surface or purpose. An older catalog keeps ordinary observations. A refusal, expired approval, changed target, timeout or possible effect never permits replay via another route.

For utilities read [the shared request](guidance/utility.md) and just the matching group. For an existing terminal or folder start with [terminal](capabilities/shell.md) or [Explorer and Finder](capabilities/explorer.md). For a named launch see [applications](capabilities/application.md). For live Office objects see [Office](capabilities/office.md).

## Combined action and readback

On a direct MCP connection with `actionReadback.version:1`, prefer one call for a supported action and its first fresh observation. Read the catalog before observing. Use the same session and the immediately preceding observation ID. The connector derives the target and runs one ordinary read after a verified or delivered-unverified action. Every other tool call clears this association, except a desktop `act` whose receipt reports `observationReusable:true`. The option is absent on older connections and in Chat.

| Previous observation | Method | Optional `params.readback` |
|---|---|---|
| Desktop control candidates | `act` | `controls` |
| Approved desktop PNG | `act` | `controls` for candidate checks or `visual` for a required image |
| Selected window without image | `act` | `window` |
| Utility purpose | `act` with utility | `utility` |
| Native folder or terminal | `act` with matching surface | `explorer` or `terminal` |
| Application purpose | `application.open` | `application` |

Check the original receipt first. `result.readback.ok:true` carries the new observation at `result.readback.result`. Inspect the expected control, document or surface effect. Visual mode returns the image as one MCP image block. A utility observation only prepares the next step. Check the utility output separately. For named launch require `namedApplication:true`. If `foregroundKnown:false` appears, stop before using any foreground-bound action. Never infer readiness from a process alone.

Invalid options and stale bindings fail before dispatch. Missing, failed, partial or ambiguous readback cannot authorize a repeat. Retain the original operation ID and outcome. Use read-only status and fresh evidence to reconcile uncertainty. Stop on lost focus, permission failure or interruption. A timeout includes both calls, so budget for the action and one observation. Omit the option for an expected focus switch other than a named launch.

### When a click cannot be verified

Check the MCP error flag and content type before decoding the text block. Preserve the original operation ID. Never infer delivery from a parse exception, a screenshot or a browser focus report.

| Evidence | Interpretation and next step |
|---|---|
| `ok:false`, `dispatched:false`, `stage:"readback-preflight"` | The connector rejected this invocation before calling the runtime. `FOREGROUND_UNKNOWN` means the observation lacked a verified foreground. `READBACK_STALE` means no matching binding remains. Discard the observation. |
| `CLIENT_BUSY` | Too many requests are waiting on this connection. This one was not sent, and later ones are refused too until the waiting ones finish. Read their replies, check fresh evidence, then continue from the refused step. Send one action at a time. |
| `ok:false`, `dispatched:false`, `stage:"input-validation"` | The runtime rejected the click before input. With `observe.foregroundClickGuard:true`, candidate clicks and combined visual clicks check the window at the point. Stop on `TARGET_OCCLUDED` or `FOCUS_CHANGED`. Never drop readback to bypass the refusal. |
| Delivery receipt with `result.readback.ok:false` | Retain the receipt. A foreground loss during readback cannot undo the input. Only fresh evidence can establish the effect. |
| Non-JSON text, a missing receipt, a transport failure or `outcome-unknown` | Stop input. Respect a host refusal. When permitted, check `operation.status` with the original ID and obtain fresh read-only evidence. `OPERATION_UNKNOWN` only means the session has no matching entry. Never retry automatically. |

On macOS, optional `result.timing.preForegroundIssue` and `postForegroundIssue` describe the respective context samples. `AX_APPLICATION_UNAVAILABLE`, `AX_WINDOW_UNAVAILABLE` and `AX_BOUNDS_UNAVAILABLE` identify the missing accessibility evidence. `WINDOW_NOT_MATCHED` and `WINDOW_AMBIGUOUS` indicate a missing or non-unique window match. Check [transition readiness](readiness.md) before deciding on a fresh observation. A recovered sample cannot prove uninterrupted focus.

## Check the result

`verified` confirms a driver effect, not overall task completion. `delivered-unverified` requires fresh image/readback to verify the effect. `refused` reports a typed allowlisted reason without raw content. `outcome-unknown` forbids blind replay. `operation.status` places operationId at the gateway level, not inside params. Resume requires the person's local Resume control and fresh observation. Close with `session.close` on completion/cancel; connector EOF also revokes.

See [session approval](capabilities/session.md), [data handling](data-and-consent.md) and [observation freshness](client-state.md).
