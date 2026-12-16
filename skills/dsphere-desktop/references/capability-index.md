# Desktop capability index

Check the direct connector for [combined action and readback](capability-discovery.md#combined-action-and-readback) before planning a separate observation.

Read [discovery](capability-discovery.md) and [consent](data-and-consent.md) first. Choose one group below. The list covers both platforms and optional builds. Check the connected catalog before use.

For `act` with `action:"utility"` use [request rules](guidance/utility.md). Each JSON file maps gateway methods and describes the group’s utility fields. Provider data stays local. Check [results](capability-discovery.md#check-the-result) after every step.

| Group | Methods, actions and operations | Contract |
|---|---|---|
| [Application launch and lifecycle](capabilities/application.md) | `application.list`, `application.launch`, `application.open`, `application.kill`, `permissions.open`, `app-responsive` | [JSON](contracts/application.json) |
| [Calendar and reminders](capabilities/calendar.md) | `calendar-event`, `calendar-list`, `calendar-add`, `reminders-list`, `reminder-add` | [JSON](contracts/calendar.json) |
| [Clipboard](capabilities/clipboard.md) | `clipboard-read`, `clipboard-write`, `clipboard-copy`, `clipboard-paste` | [JSON](contracts/clipboard.json) |
| [Printers and scanners](capabilities/devices.md) | `printers`, `print`, `print-jobs`, `scanners`, `scan` | [JSON](contracts/devices.json) |
| [Documents and conversion](capabilities/documents.md) | `document-compare`, `document-convert` | [JSON](contracts/documents.json) |
| [Excel and spreadsheets](capabilities/excel.md) | `excel.range.inspect`, `excel.range.reconcile`, `excel.range.replace`, `csv-read`, `csv-export`, `workbook` | [JSON](contracts/excel.json) |
| [Explorer and Finder](capabilities/explorer.md) | `select`, `open-folder`, `create-folder`, `rename`, `copy`, `move`, `recycle` | [JSON](contracts/explorer.json) |
| [Feishu and Lark](capabilities/feishu.md) | `feishu-contacts`, `feishu-chats`, `feishu-messages`, `feishu-reply`, `feishu-document`, `feishu-create`, `feishu-append`, `feishu-calendar`, `feishu-event` | [JSON](contracts/feishu.json) |
| [Files, searches and archives](capabilities/filesystem.md) | `file-search`, `file-read`, `file-create`, `file-append`, `zip-list`, `zip-create`, `zip-extract`, `indexed-search`, `file-preview`, `file-open`, `file-metadata`, `wait-for-file`, `file-watch`, `file-batch` | [JSON](contracts/filesystem.json) |
| [Keyboard, mouse and controls](capabilities/keyboard-mouse.md) | `act`, `click`, `move`, `mouse_down`, `mouse_up`, `open`, `select`, `type`, `set-value`, `key`, `hold_key`, `shortcut`, `scroll`, `drag`, `wait` | [JSON](contracts/keyboard-mouse.json) |
| [Local email drafts](capabilities/mail.md) | `mail-draft` | [JSON](contracts/mail.json) |
| [Images and audio](capabilities/media.md) | `image`, `image-ocr`, `audio-record`, `audio-play`, `audio-transcribe` | [JSON](contracts/media.json) |
| [Native control pilots](capabilities/native.md) | `engine.probe`, `native.inspect`, `native.controls`, `native.execute`, `native.reconcile` | [JSON](contracts/native.json) |
| [Network status](capabilities/network.md) | `network-status` | [JSON](contracts/network.json) |
| [Observation and evidence](capabilities/observation.md) | `observe`, `operation.status` | [JSON](contracts/observation.json) |
| [Live Office objects and export](capabilities/office.md) | `office.text.inspect`, `office.text.replace`, `office.text.reconcile`, `app-capabilities`, `report-create`, `office-read`, `office-write`, `office-pdf`, `office-review`, `office-edit`, `office-export` | [JSON](contracts/office.json) |
| [Outlook mail and calendar](capabilities/outlook.md) | `outlook-search`, `outlook-attachments`, `outlook-attachment`, `outlook-draft`, `outlook-reply-draft`, `outlook-calendar`, `outlook-event` | [JSON](contracts/outlook.json) |
| [PDF reading, rendering and edits](capabilities/pdf.md) | `pdf-text`, `pdf-merge`, `pdf-split`, `pdf-render`, `pdf-fill`, `pdf-annotate`, `pdf-rotate`, `pdf-watermark`, `pdf-redact` | [JSON](contracts/pdf.json) |
| [Notes and Photos](capabilities/personal.md) | `notes-search`, `notes-create`, `notes-update`, `photos-search`, `photos-album`, `photos-import`, `photos-export` | [JSON](contracts/personal.json) |
| [PowerPoint presentations](capabilities/powerpoint.md) | `slides` | [JSON](contracts/powerpoint.json) |
| [Checkpoints and recovery](capabilities/recovery.md) | `task-checkpoint`, `task-resume`, `task-rollback` | [JSON](contracts/recovery.json) |
| [Session scope and approval](capabilities/session.md) | `session.status`, `live.frame`, `session.request`, `live.start`, `live.stop`, `live.annotate`, `live.correct`, `session.close`, `cancel` | [JSON](contracts/session.json) |
| [Terminal commands and navigation](capabilities/shell.md) | `select-text`, `page-up`, `page-down`, `run` | [JSON](contracts/shell.json) |
| [System, displays and settings](capabilities/system.md) | `system-info`, `applications`, `settings`, `notifications`, `volume`, `display`, `accessibility`, `power-status`, `removable-drives` | [JSON](contracts/system.json) |
| [Windows, dialogs and waits](capabilities/windows.md) | `dialog-open`, `dialog-folder`, `dialog-save`, `window-list`, `window-activate`, `window-place`, `window-maximize`, `window-minimize`, `window-restore`, `wait-for-window`, `wait-for-element`, `wait-for-idle`, `ui-watch` | [JSON](contracts/windows.json) |
| [Word documents](capabilities/word.md) | `document` | [JSON](contracts/word.json) |
| [Workflows, tasks and recording](capabilities/workflows.md) | `task.catalog`, `task.plan`, `recognition.observe`, `recognition.resolve`, `recognition.object.learn`, `workflow.list`, `workflow.get`, `workflow.describe`, `workflow.status`, `workflow.repair.get`, `recording.status`, `recording.drafts`, `recording.native`, `recording.excel`, `recording.office`, `step.execute`, `task.execute`, `task.run`, `task.continue`, `workflow.save`, `workflow.advance`, `workflow.run`, `workflow.continue`, `workflow.reconcile`, `workflow.delete`, `workflow.repair.accept`, `workflow.stop`, `recording.start`, `recording.demonstrate`, `recording.restore`, `recording.arm`, `recording.application`, `recording.redo`, `recording.edit`, `recording.capture`, `recording.pause`, `recording.resume`, `recording.unsupported`, `recording.discard`, `recording.save` | [JSON](contracts/workflows.json) |
