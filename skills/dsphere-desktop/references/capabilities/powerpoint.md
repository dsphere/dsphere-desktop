# PowerPoint presentations

Create a new PPTX from an array of slide strings. See [live Office](office.md) for an existing presentation.

Use the [utility request and consent rules](../guidance/utility.md). See the [command contract](../contracts/powerpoint.json) for exact field names, types and input counts.

|Operation inside command|Arguments and behavior|
|---|---|
|`slides`|Create PPTX from an array of strings in `slides`.|

For `office-edit`, set `edit.kind` and a one-based `slide`. Use `slide-text` with a one-based `shape` and `text`, `slide-picture` with one image input, `slide-chart`, `layout` with `layout` from 1 to 12, or `notes` with `text`. Verify the selected slide after the edit.

[Example requests](../examples/office.md)

[Capability index](../capability-index.md)
