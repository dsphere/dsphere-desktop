# Session scope and approval

`session.request` accepts `{scope: "desktop" | "windows", provider?: "actual-provider-id", reason?: "plain text up to 500 characters"}`. Scope defaults to windows for older clients. Both platforms accept optional booleans `foreground` for window scope and `applicationControl` for desktop scope. Both default to false. When local approval is needed, the top bar shows the scope, destination and duration. Only the person can choose Yes. No client argument grants approval.

When prompted on Windows and macOS the top bar presents Yes and No. The request expires after 60 seconds. `CONSENT_DECLINED` means No. `CONSENT_EXPIRED` means that nobody answered: tell the person to be at the computer, and request again only after they reply. Yes approves the displayed targets, destination and permissions for 15 minutes. The runtime shows focus access when `foreground: true` is requested for windows, or launch and forced termination when `applicationControl: true` is requested for desktop scope. A previously saved matching desktop grant may still return `standingGrant: "used"`. Stop or the installed program’s `always-allow off` command revokes it. Never use desktop input to approve a request or bypass takeover.

## Existing conversation window

Only when `conversationWindow.version:1` is advertised and the person requested that app, `session.request` with `scope:"windows"`, `foreground:true` and `conversationApp:"codex"` proposes the single eligible running Codex window. Include the actual provider if evidence leaves the computer. Local approval is still required. Missing or ambiguous targets fail before access. Never retry another route after a refusal or uncertain action. Read controls with `includeScreenshot:false`. Confirm every send with `dangerous:true`.

## Fast Mode

When the runtime advertises `fastMode.version:1`, add `taskSpeed:"fast"` to the initial `session.request` for one-time execution. Omission or `"standard"` preserves ordinary behavior. Example for a selected window with an external evidence provider, replacing the provider ID with the actual approved destination.

```json
{"method":"session.request","params":{"scope":"windows","provider":"actual-provider-id","taskSpeed":"fast"}}
```

Check the successful result for `taskSpeed:"fast"` and `keepsWorkflow:false`. The same fields appear on `session.status` and each fast observation. One session may contain multiple individually checked actions. The speed stays fixed through pause and resume. Usual consent, task scope, API priority, per-step confirmation, operation IDs, metering and takeover apply. If a fast grant cannot be confirmed, close any returned session and stop.

Use direct observations and actions. Do not call `task.*`, `step.execute`, `workflow.*`, `recording.*`, `recognition.*` or task checkpoint, resume or rollback utilities. This includes `task.execute`, which saves a definition in standard mode. `FAST_MODE_KEEPS_NO_WORKFLOW` is a refusal. Never switch sessions to bypass it. Report the requested result and close, including on failure. Normal output files and local operation safety records can remain. No replayable task is created.

### Optional live window

Use this only on a direct connection advertising `fastMode.live.version:1`. The user must want a live visual check or guidance. Prefer an API, then controls. For changing visuals that require images, explain the destination and let the person hide private content. Request Fast Mode for **exactly one selected foreground window**. Never use display scope, a standing desktop grant, or a background session for a live view. macOS needs screen recording access and version 14 or later. Windows needs a working window capture device.

| Method | Gateway | Parameters and result |
|---|---|---|
| `live.start` | invoke | Send the granted target. Wait for the person's separate local confirmation. The first reply contains a PNG, `streamId`, `sequence`, `viewId`, `changes` and `ageMs`. |
| `live.frame` | read | Send `streamId`. Optional `afterSequence` waits up to one second for a newer sample. A changed sequence can have the same view. |
| `live.annotate` | invoke | Send `streamId`, current `viewId` and `rect:[x,y,width,height]`. Use integers in ten-thousandths of the window from the top left. Keep it inside the window. Shows one click-through highlight for up to 1.5 seconds. |
| `live.stop` | invoke | Send `streamId`. End capture, remove the outline and discard the frame. The task stays open. |
| `live.correct` | invoke | Empty parameters. In either Fast scope, even without an active stream, pause for a typed change in the outside conversation. Never copy the text into this call. |

Use the granted session ID on each call. No operation ID. Example with placeholder IDs.

```json
{"method":"live.start","sessionId":"approved-session","params":{"target":"approved-window"}}
```

The colored outline identifies the live window. At most five captures a second for up to 30 seconds per approval. Only the latest image is retained. The outside agent reads the image block and interprets changes. The runtime samples during actions. A receipt can include `live.sequence` and `live.changes`. On a serial connection, request the next frame between calls. A frame is a hint and has no input binding. Reobserve before acting. Never click a highlight or treat change counts as success.

On a typed correction, discard the old plan and pause immediately. For an in-flight call the person can use Take over at any time. Wait for local Resume, then use fresh evidence. Unknown dispatch ends further input. Stop on expired, refused, incomplete, protected, moved or stale evidence. Never resume a feed automatically, broaden the scope or switch capture routes. End the view before finishing, then close the session. No recording, voice, workflow or additional model call.

## Trusted outside task approval

For ordinary verification, use the current session ID with `observe` or `operation.status`. Use ordinary selection only when needed. Do not add `dangerous` just for verification. Keep all actual risky actions marked.

If `taskLaunch.available` is true, a user-requested direct desktop task from an agent app that the person has approved starts without a second capture and input prompt. The authenticated connector is responsible for honoring the person's request and evidence destination. The runtime checks the installed connector and the app that started it, not the original user gesture. A successful response has `agentTaskLaunch: true`. A task launch cannot approve extra application privileges, window scope or protected steps. Never open a session for an unsolicited task.

The first launch from each agent app shows the Yes/No bar with the app's name, even though `taskLaunch.available` is true. So does the next launch from each app after the person presses Stop. Tell the person to choose Yes if they want the task. That session returns `agentTaskLaunch: false`, and later launches from the same app start without the bar. An app that the system cannot identify asks every time. After Stop, start again only when the person asks you to continue. If they decline, do not repeat the request.

For an already-open application, omit `applicationControl`. If needed, use [window activation](windows.md) with an exact target, then check fresh foreground evidence before input. In Fast Mode use the returned [control readback](observation.md#fast-mode-readback) when complete. Avoid a second observation for the same result.

After an in-place update, a previously running connector can report `taskLaunch.available:false`. Before starting a new task, check the connected version and reconnect the installed MCP entry if it is stale. Recheck status and capabilities. Respect the live catalog and never reconnect to repeat a refused action or avoid a permission decision.

For signed approval, an outside host can supply a proof when the catalog reports `taskApproval.available` and the host has obtained a local user decision explicitly covering this task, primary-screen capture, foreground input, provider and application control. The task host owns the decision and private key. Do not give keys or proofs to the model. A general tool approval, caller name, subscription or Boolean is insufficient. If unsupported, omit the proof and follow the runtime's launch policy.

1. The distributor pins the trusted approval issuer's 32-byte Ed25519 public key as unpadded base64url in `DSPHERE_DESKTOP_TASK_APPROVAL_PUBLIC_KEY` when building Desktop. This key is separate from entitlement signing. There is no request-supplied key or automatic trust enrollment.
2. On the same MCP connection, get runtime status immediately before starting the task. Use the latest `taskApprovalChallenge.nonce`, `instance` and `generation`. A challenge expires after 60 seconds and is consumed by one start attempt.
3. Create a UTF-8 JSON object with exactly `taskId` (opaque), `nonce`, `instance`, `generation`, `scope` set to `desktop`, `provider` (null for local), `applicationControl` (Boolean) and `approved` set to true. Encode the bytes as unpadded base64url. Sign the ASCII prefix `dsphere-desktop-task-v1.` followed by that encoded body. The proof is the encoded body, a dot and the unpadded base64url signature.
4. The host attaches it to the `session.request` or `dsdesktop_start` tool call in `params._meta["dsphere.com/task-approval"]`, outside `arguments`. Check `verifiedTaskApproval` in the successful session result. Invalid proof returns `TASK_APPROVAL_INVALID`. Stop on errors and do not replay a proof. Close the session when the task ends.

This trust path creates no standing grant. Scope changes, restarts and expired grants require fresh approval. Protected steps still prompt locally. On Windows and macOS the expanded top bar replaces Take over and Stop with Confirm and Cancel while a decision is pending. The original controls return when the decision ends. The emergency Stop shortcut remains available. Only a visible, reachable prompt can authorize a step. `CONFIRMATION_UNAVAILABLE` indicates a presentation failure, `CONFIRMATION_EXPIRED` a timeout and `CONFIRMATION_DECLINED` a cancellation. None authorize retry.

## Session status and closure

Inspect `session.status` for state. Respect pause, takeover, expiry and cancellation. Only the person can resume. An MCP `notifications/cancelled` ends only the request it names and keeps the session. No result follows, and input already sent is not undone, so observe again before acting. Older versions end the whole session instead. If the person wants the task to stop, also close the session. End the session with `session.close` when finished. [Check the result](../capability-discovery.md#check-the-result) before reporting completion.

[Capability index](../capability-index.md)
