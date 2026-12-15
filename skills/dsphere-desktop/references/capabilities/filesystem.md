# Files, searches and archives

Use scoped relative names for file operations. Use [Explorer or Finder](explorer.md) for the visible folder.

Use the [utility request and consent rules](../guidance/utility.md). See the [command contract](../contracts/filesystem.json) for exact field names, types and input counts.

|Operation inside command|Arguments and behavior|
|---|---|
|`file-search`|Current folder. Optional name substring, extension, min/max bytes, after (inclusive) and before (exclusive) Unix seconds, contains (literal UTF-8 text). Up to 100 hits. Check truncated.|
|`file-read`, `file-create`, `file-append`|Read or append one input. Create uses output. Supply text for create and append.|
|`zip-list`, `zip-create`, `zip-extract`|List one archive, compress inputs to ZIP, or extract one ZIP to a new folder. Maximum 128 entries and 16 MiB expanded.|

|Operation|Required command fields|Inputs|Output|
|---|---|---|---|
| `indexed-search` | `query` | folder | — |
| `file-preview` | — | 1 | — |
| `file-open` | `app` | 1 | — |
| `file-metadata` | — | 1 | — |
| `wait-for-file` | `name`, `seconds` | folder | — |
| `file-watch` | `seconds` | folder | — |
| `file-batch` | `mode`, `destinations` | 1–16 | — |

Wait or watch for 1–15 seconds per call. Observe again afterwards. A file wait checks two matching size and modification samples. An event alone cannot establish download completion. Index search covers names in the selected folder and can miss unindexed files. For `file-open`, choose `editor` for text, `paint` on Windows for images, or `preview` on macOS for images and PDFs. Windows preview requires a registered Preview verb.

For a batch use mode copy, move or rename and one destination per input in order. Copy and move can target an existing child directory with a relative slash path. Keep extensions unchanged. Review the complete mapping once. Preflight checks do not make a batch atomic. On an interrupted or uncertain batch, inspect the affected names and never repeat the whole batch automatically.

For a verified rollback plan see [checkpoints](recovery.md).

## Find a report

Example `request`

```json
{"root":"Documents","command":{"operation":"file-search","extension":"csv","name":"report"}}
```

Look for an exact name in `files` and check `truncated`. A batch returns `completed`. Inspect each affected name before continuing.

[Capability index](../capability-index.md)
