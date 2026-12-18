# Desktop tasks through the gateways

Use this guide for work that the [basic tools](basic-task.md) do not cover, such as Office, files, the terminal and workflows, and for every desktop task if `dsdesktop_start` is not in the tool list. The [rules of the Skill](../../SKILL.md#rules-that-always-apply) apply here too.

## Start a task

**Fast Mode for one-time tasks.** When the user asks for fast or one-time execution, check for `fastMode.version:1` and request [a fast session](../capabilities/session.md#fast-mode) with `taskSpeed:"fast"`. Confirm `taskSpeed:"fast"` and `keepsWorkflow:false` in the grant. If unavailable, stop and report it. Never create, record, teach, run or offer to save a workflow, even temporarily. The connected agent interprets fresh evidence and decides the next action. With `fastReadback.version:1`, check [automatic readback and bounded waits](../capabilities/observation.md#fast-mode-readback) before requesting another observation. With `fastSteps.version:1`, send clear consecutive steps [in one call](../capabilities/keyboard-mouse.md#several-steps-in-one-call). With `fastList.version:1`, read [short control lists](../capabilities/observation.md#short-control-lists). Always close the session after verifying the result or stopping.

When `fastMode.live.version:1` is available, follow [live window guidance and corrections](../capabilities/session.md#optional-live-window). Live images require a visual need, one selected foreground window and separate local confirmation. A live frame never authorizes input. On a typed change pause with `live.correct`, wait for local Resume and obtain fresh evidence.

**Use system and application APIs first.** Select the matching [direct operation](../capability-discovery.md#api-first-desktop-tasks) before requesting a control tree or image. If discovery cannot support the task and nothing was dispatched, use accessibility controls next. Request a screenshot only if the controls are insufficient or the task itself requires a visual check. Never change routes after refusal, stale evidence, timeout or possible dispatch.

For a build advertising `nativePilot` or `excelPilot`, follow [pilot scope and recovery](../windows-automation.md#pilot-pauses-and-recovery). A paused capability or uncertain result stops dependent actions. Never change rollout switches on the user's behalf to bypass a refusal.

When the catalog advertises `utility`, use [local desktop utilities](utility.md) for scoped files, documents, media, clipboard, dialogs, windows, notifications, print and settings. Each request requires a fresh observation. Follow the connected catalog’s confirmation policy. Session consent can cover basic checks and creating new files from inline data. Existing-file access and sensitive actions require a separate local decision. For waits, batch changes, checkpoints, PDF edits, Office, scanner, account and personal-app actions follow [the capability index](../capability-index.md). Request only data the person asked to use. Never use clipboard or file operations to bypass a protected prompt or terminal rule.

When the catalog advertises `explorer` or `terminal`, prefer [Explorer or Finder](../capabilities/explorer.md) and [terminal operations](../capabilities/shell.md) for those tasks. Use ordinary UI evidence on unsupported discovery. Every file change needs local confirmation. When `terminal.confirmation` lists exceptions, a plain literal echo or a listed directory query without arguments can use the current session. Keep `dangerous: true` for risky behavior, including custom shell overrides. Never use generic keys, paste or an alternate shell to bypass that decision.

When `taskLaunch.available` is true, the person's request to run a desktop task in the installed outside agent approves basic primary-screen capture and input for that task. Identify the actual evidence provider and let the person hide private content before starting. The person approves each agent app once on the Yes/No bar. After that, its direct desktop sessions start immediately. Each lasts up to 15 minutes with Take over and Stop. Background tasks and unrelated requests cannot use this policy. Extra application control still needs its own approval.

Reuse the approved session for the entire task including result verification. Never request another session or mark an ordinary selection dangerous just to verify a result. If the outside host can attest the person's explicit approval for this exact scope, the runtime can verify a [one-use task proof](../capabilities/session.md#trusted-outside-task-approval). The host supplies it outside tool arguments. Never invent an approval. Changes to existing files, risky or unclassified terminal commands and other protected actions still require a separate local decision.

For Office tasks, check `office` and `excelPilot` before starting. Use a local window session for live objects. Use [direct Office operations](../capabilities/office.md#bound-object-methods) for ranges, paragraphs and shapes.

Before a desktop task read [discovery](../capability-discovery.md) and [data and consent](../data-and-consent.md). Use the [capability index](../capability-index.md) to load just the relevant group, plus its shared rules and JSON contract as needed. The example below assumes an API-first catalog and a requested system check. Every step in detail: [EN task guide](../desktop-automation.en.md) / [中文任务指引](../desktop-automation.zh-CN.md).

```text
dsdesktop_get_runtime_status {}
dsdesktop_list_capabilities {}
dsdesktop_list_instances {}                       (more than one runtime: select the user's intended instance)
dsdesktop_invoke {method: "session.request", params: {scope: "desktop", provider: "<actual-provider-id>"}} -> sessionId, target IDs after Allow
dsdesktop_read {method: "observe", sessionId, params: {target: "<approved-target>", purpose: "utility"}} -> observationId on an apiFirst runtime
dsdesktop_invoke {method: "act", sessionId, operationId: "<new>", params: {observationId, action: "utility", request: {command: {operation: "system-info"}}}}
Check the requested result and observe afresh before another action.
dsdesktop_invoke {method: "session.close", sessionId}
```

- Status and capabilities first. More than one runtime: `dsdesktop_list_instances` and select the user's intended instance explicitly. Never guess or start another runtime.
- `session.request` needs the actual evidence provider unless inference is local. On Windows and macOS, when the initial bar appears, wait for the person to choose Yes or No. A window request proposes the foreground window or the sole eligible window. Request `foreground: true` only when focus is needed. Use `applicationControl: true` only with explicit desktop scope when app lifecycle operations are needed. Never approve a request yourself.
- Keep the returned `sessionId` and opaque target IDs. Native observations omit the image. When a visual observation returns both a PNG and foreground controls, read them together.
- For UI fallback, prefer a current `candidate` for click/type when its label, role, state and frame identify the intended enabled control; otherwise use image coordinates. Never combine candidate and coordinates. Accessibility may be partial, unavailable or timed out; the image remains usable.
- Each action takes the exact observation ID and a new opaque operation ID, and consumes that observation. Read fresh evidence after every action, checking control values/states and visible effects. Never guess pixel positions, silently rescale images or reuse stale candidates. A refused or unknown action never authorizes automatic coordinate replay.
- For an explicit application request on Windows or macOS, prefer `application.open` when both the runtime and gateway offer it. Use a fresh desktop observation, a unique gateway `operationId` and `{observationId, name}`. The person confirms the resolved executable or bundle once. Use launcher search only on older builds or a confirmed `not-found` with `dispatched: false`. Never fall back after denial, ambiguity or uncertain delivery. Observe the foreground before any input.
- Path-based launch and forced termination require extra lifecycle consent, then `application.list` and `application.launch` / `application.kill` ([task guide](../desktop-automation.en.md#application-lifecycle)).
- Close your session with `session.close` when finished, cancelled or no longer needed; never leave it open during unrelated work.

## More

Error codes, confirmation and pauses: [results and recovery](results.md). One subject: [capability index](../capability-index.md).
