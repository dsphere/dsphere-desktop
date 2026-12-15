# Account permissions and identifiers

An administrator or the person provisions a delegated token in the local runtime environment, outside Chat and tool arguments. Use DSPHERE_GRAPH_USER_TOKEN for Microsoft Graph, DSPHERE_FEISHU_USER_TOKEN for Feishu, or DSPHERE_FEISHU_REGION=international with DSPHERE_LARK_USER_TOKEN for Lark. Use only the scopes needed. Expired tokens require renewal outside the task. Never print or store tokens in a checkpoint. Provider requests go only to the corresponding service. Never send local contents to the planner.

Use chat, message, document, calendar and attachment IDs from the selected account. Review the exact parent message and body before a Feishu reply. Document creation and appending text are separate effects. Outlook drafts are unsent. Attachment output must match its supported extension. Dates use UTC YYYYMMDDTHHMMSSZ. Calendar add creates a real event. Windows Calendar and Reminders use Microsoft Graph and the default To Do list. macOS uses EventKit. Notes and Photos are Mac-only. Search notes by title and append plain text by returned ID. Search Photos by exact album title, import a supported image into one album or export a local asset by ID as a PNG preview. No automatic download of cloud-only assets.

[Utility requests](utility.md) · [Capability index](../capability-index.md)
