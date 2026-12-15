# PDF reading, rendering and edits

Preserve the original and verify the new document before sharing.

Use the [utility request and consent rules](../guidance/utility.md). See the [command contract](../contracts/pdf.json) for exact field names, types and input counts.

|Operation inside command|Arguments and behavior|
|---|---|
|`pdf-text`, `pdf-merge`, `pdf-split`, `pdf-render`|Text takes optional pages. Merge inputs in order. Split keeps selected pages in source order. Render takes page and outputs PNG. Page numbering starts at 1.|

|Operation|Required command fields|Inputs|Output|
|---|---|---|---|
| `pdf-fill` | `field`, `text` | 1 | pdf |
| `pdf-annotate` | `page`, `text` | 1 | pdf |
| `pdf-rotate` | `page`, `degrees` | 1 | pdf |
| `pdf-watermark` | `page`, `text` | 1 | pdf |
| `pdf-redact` | `page`, `rect` | 1 | pdf |

PDF actions write a new file. Use one-based pages and 90, 180 or 270 degrees. Fill targets a unique editable top-level AcroForm text field. Watermark adds a removable ASCII stamp, up to 40 characters. Redaction outputs **only the selected page** as a new image-only PDF. Specify [x,y,width,height] in pixels from the upper-left of the matching pdf-render output. Verify the rendered result before sharing.

## Render a page

Example `request`

```json
{"inputs":["report.pdf"],"output":"page-one.png","command":{"operation":"pdf-render","page":1}}
```

Check the new PNG before referring to its pixel coordinates.

[Capability index](../capability-index.md)
