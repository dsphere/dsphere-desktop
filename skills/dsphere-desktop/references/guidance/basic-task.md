# Basic desktop tasks

Use these tools for ordinary tasks in apps on this computer: look, click, type, press keys, scroll, drag and open an app. Use them only if your client lists `dsdesktop_start`. If it does not, follow [desktop tasks through the gateways](gateway-task.md). The [rules of the Skill](../../SKILL.md#rules-that-always-apply) apply to every step.

Is there a better way than the screen? For files, folders, the terminal, the clipboard, live Office documents and other listed services, use the [direct operations](../capability-discovery.md#api-first-desktop-tasks) through `dsdesktop_read` and `dsdesktop_invoke`. They need a session too: see [below](#other-tools-in-the-same-task). For a website, use the browser tools.

## A whole task

```text
dsdesktop_start {provider:"<the service that receives your screen content>"}  -> view 41 and its controls
dsdesktop_click {view:41, on:"e12"}                                           -> view 88
dsdesktop_type  {view:88, on:"e12", text:"headlamps"}                         -> view 97
dsdesktop_key   {view:97, key:"return"}                                       -> view 160: check the result here
dsdesktop_end   {}
```

1. **Start** only for a task that the person asked for. Say which service receives screen content, and let the person hide private content first. The top bar may ask them to choose Yes. They have 60 seconds. Never click the bar yourself.
2. **Act on the latest view.** Each reply has one new `view` number. Give that number to the next action. It proves that you have read the reply, so never guess it and send one action at a time.
3. **Check the effect** in the view of the reply. `receipt.state: "delivered-unverified"` only means that the input was sent. Some apps draw the effect late: use `dsdesktop_wait` or look again. Never send the input again to make sure.
4. **End** when the task is done, refused or stopped. Then report what you saw, not what you sent.

A session lasts up to 15 minutes. It keeps no workflow.

## Views

| View | How to get it | What you can use |
|---|---|---|
| Controls | `dsdesktop_look {}` | `on` with a control ID. Small and exact, so prefer it |
| Screen | `dsdesktop_look {what:"screen"}` | `on`, or `x` and `y` in pixels of that picture |
| Area | `dsdesktop_look {area:[x, y, width, height]}` after a screen view | `x` and `y` in pixels of the enlarged picture |

- The control list is a separate text block. `e12 button "Search" @734,144` is a control that you can use. A line with `-` is only text. `off` means disabled, `="..."` is the value, and `in dialog` or `in menu` is on top of the rest.
- `unchanged: true` means that the same list still applies, with the new view number.
- `complete: false` means that controls are missing. Look at the screen before you conclude that something is not there.
- `dsdesktop_look {find:"save", role:"button"}` searches the list that you already have. It reads nothing new and keeps the view.
- `then: "controls"` or `then: "screen"` chooses what an action returns. Ask for a picture only if the look matters or the controls are not enough. `maxEdge: 800` makes it smaller.
- Use the pixels of the picture as they are. Never scale them.

## Actions

- **Type:** a field that has text needs `existing`. `replace` sets the whole value. `insert` types at the cursor. Otherwise you get `TEXT_EXISTS`, and nothing is sent. A line break presses Return, which can send a message in a chat. At most 4096 bytes.
- **Keys:** `return`, `tab`, `escape`, `backspace`, `delete`, `space`, `up`, `down`, `left`, `right`, `home`, `end`, `pageup`, `pagedown`, `f1` to `f12`, letters and digits. Use `cmd` for shortcuts on macOS and `ctrl` on Windows: `{key:"s", modifiers:["cmd"]}`.
- **Scroll and drag** need a screen view. With a controls view, use the `pagedown` key.
- **Steps:** use `dsdesktop_steps` if the next 2 to 6 steps are already clear, such as click a field, type and press Return. Each step is checked against a fresh read. If one is in doubt, the rest is not sent. Text in a step has no line break: use a `key` step. `stopped.after` is the number of steps that were sent. Continue from the new view and never send the whole list again.
- **Open an app:** `dsdesktop_open_app {view, name:"Notes"}`. The person confirms it. `inFront: false` means that you must look before any input. Open apps this way and not through the launcher.
- **Dangerous steps:** set `dangerous: true` on anything that deletes, sends, pays, submits or cannot be undone. The person confirms it on the top bar. `CONFIRMATION_DECLINED`, `CONFIRMATION_EXPIRED` and `CONFIRMATION_UNAVAILABLE` mean that nothing was sent. Do not repeat the step. Ask in chat.

## If something does not work

A failed call has `ok: false` and a `code`. Often it also has a fresh view, so you can decide at once. `readCode` says why there is no view: call `dsdesktop_look`.

| Code | Do |
|---|---|
| `INPUT_INVALID` | Nothing was sent. Correct the named `field` as `accepts` says |
| `VIEW_STALE`, `LOOK_FIRST` | Nothing was sent. Use the view of the last reply, or look |
| `OUTCOME_UNKNOWN` | The action may have run. **Never repeat it.** Look, call `dsdesktop_end` and tell the person. `RECONCILIATION_REQUIRED` follows if you try to go on |
| `CONSENT_DECLINED` | The person chose No. Stop. Ask again only if they want it |
| `CONSENT_EXPIRED` | Nobody answered. The person must be at the computer. Tell them in chat and start again only after they reply |
| `SESSION_NOT_READY` | Usually the person took over. Stop and wait. Only their Resume continues. Then look |
| `SESSION_UNKNOWN`, `SESSION_EXPIRED`, `SESSION_TERMINAL` | The session is over, often because the person pressed Stop. Start again only if they agree |
| `SESSION_OPEN` | You already have a task. Look, or end it first |
| `TARGET_OCCLUDED`, `CANDIDATE_DISABLED`, `CANDIDATE_INVALID` | Decide again from the new view. Never replay it as a click on coordinates |
| `TYPED_TOOLS_UNAVAILABLE` | This version cannot use these tools. Use the [gateways](gateway-task.md), and tell the person that an update is available |
| Subscription, permission or other setup codes | [Results and recovery](results.md#errors-and-situations). Never work around them |

`appChanged: true` means that another window came to the front. Read the new view before you go on.

## Other tools in the same task

`dsdesktop_start` returns `sessionId`. You can use it with `dsdesktop_read` and `dsdesktop_invoke` for a direct operation. After any call to another Desktop tool, call `dsdesktop_look` before the next typed action. One session is enough for the whole task.

Use the gateways from the start for selected windows, live Office objects, live view, saved workflows and recording: [gateway guide](gateway-task.md), [capability index](../capability-index.md).
