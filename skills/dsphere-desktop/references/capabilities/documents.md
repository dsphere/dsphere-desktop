# Documents and conversion

Create a new file or compare existing files within one approved folder.

Use the [utility request and consent rules](../guidance/utility.md). See the [command contract](../contracts/documents.json) for exact field names, types and input counts.

|Operation|Required command fields|Inputs|Output|
|---|---|---|---|
| `document-compare` | — | 2 | — |
| `document-convert` | — | 1 | new file |

Comparison returns differing line numbers from bounded text extraction. Conversion supports plain text and Markdown, paragraph DOCX, line-based PPTX and CSV or XLSX from delimited rows. Text extraction from Office XML loses presentation, workbook coordinates and styling. Use live Office export for a rendered PDF.

For creation see [Word](word.md), [PowerPoint](powerpoint.md) and [Excel](excel.md).

## Compare two drafts

Example `request`

```json
{"inputs":["draft.txt","edited.txt"],"command":{"operation":"document-compare"}}
```

Check `sameText`, `count` and the first 256 `changedLines`. Identical extracted text can hide formatting differences.

[Capability index](../capability-index.md)
