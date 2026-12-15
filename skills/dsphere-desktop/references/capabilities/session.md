# Session scope and approval

`session.request` accepts `{scope: "desktop" | "windows", provider?: "actual-provider-id", reason?: "plain text up to 500 characters"}`. Scope defaults to windows for older clients. Both platforms accept optional booleans `foreground` for window scope and `applicationControl` for desktop scope. Both default to false. When local approval is needed, the top bar shows the scope, destination and duration. Only the person can choose Yes. No client argument grants approval.

When prompted on Windows and macOS the top bar presents Yes and No. The request expires after 60 seconds. Yes approves the displayed targets, destination and permissions for 15 minutes. The runtime shows focus access when `foreground: true` is requested for windows, or launch and forced termination when `applicationControl: true` is requested for desktop scope. A previously saved matching desktop grant may still return `standingGrant: "used"`. Stop or the installed program’s `always-allow off` command revokes it. Never use desktop input to approve a request or bypass takeover.

## Trusted outside task approval

For ordinary verification, use the current session ID with `observe` or `operation.status`. Use ordinary selection only when needed. Do not add `dangerous` just for verification. Keep all actual risky actions marked.

If `taskLaunch.available` is true, a user-requested direct desktop task starts without a second capture and input prompt. The authenticated connector is responsible for honoring the person's request and evidence destination. The runtime checks the installed connector, not the original user gesture. A successful response has `agentTaskLaunch: true`. A task launch cannot approve extra application privileges, window scope or protected steps. Never open a session for an unsolicited task.

For signed approval, an outside host can supply a proof when the catalog reports `taskApproval.available` and the host has obtained a local user decision explicitly covering this task, primary-screen capture, foreground input, provider and application control. The task host owns the decision and private key. Do not give keys or proofs to the model. A general tool approval, caller name, subscription or Boolean is insufficient. If unsupported, omit the proof and follow the runtime's launch policy.

1. The distributor pins the trusted approval issuer's 32-byte Ed25519 public key as unpadded base64url in `DSPHERE_DESKTOP_TASK_APPROVAL_PUBLIC_KEY` when building Desktop. This key is separate from entitlement signing. There is no request-supplied key or automatic trust enrollment.
2. On the same MCP connection, get runtime status immediately before starting the task. Use the latest `taskApprovalChallenge.nonce`, `instance` and `generation`. A challenge expires after 60 seconds and is consumed by one start attempt.
3. Create a UTF-8 JSON object with exactly `taskId` (opaque), `nonce`, `instance`, `generation`, `scope` set to `desktop`, `provider` (null for local), `applicationControl` (Boolean) and `approved` set to true. Encode the bytes as unpadded base64url. Sign the ASCII prefix `dsphere-desktop-task-v1.` followed by that encoded body. The proof is the encoded body, a dot and the unpadded base64url signature.
4. The host attaches it to the `session.request` tool call in `params._meta["dsphere.com/task-approval"]`, outside `arguments`. Check `verifiedTaskApproval` in the successful session result. Invalid proof returns `TASK_APPROVAL_INVALID`. Stop on errors and do not replay a proof. Close the session when the task ends.

This trust path creates no standing grant. Scope changes, restarts and expired grants require fresh approval. Protected steps still prompt locally. The Windows top bar replaces Take over and Stop with Confirm and Cancel while a decision is pending. The original controls return when the decision ends. The emergency Stop shortcut remains available. Only a visible, reachable prompt can authorize a step. `CONFIRMATION_UNAVAILABLE` indicates a presentation failure, `CONFIRMATION_EXPIRED` a timeout and `CONFIRMATION_DECLINED` a cancellation. None authorize retry.

## Session status and closure

Inspect `session.status` for state. Respect pause, takeover, expiry and cancellation. Only the person can resume. End the session with `session.close` when finished. [Check the result](../capability-discovery.md#check-the-result) before reporting completion.

[Capability index](../capability-index.md)
