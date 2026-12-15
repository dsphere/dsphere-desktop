# Word documents

Create a new DOCX from an array of paragraph strings. See [live Office](office.md) for a bound paragraph or a live edit.

Use the [utility request and consent rules](../guidance/utility.md). See the [command contract](../contracts/word.json) for exact field names, types and input counts.

|Operation inside command|Arguments and behavior|
|---|---|
|`document`|Create DOCX from an array of strings in `paragraphs`.|

For `office-edit`, use `edit.kind` of `replace` or `template` with `find` and `text` for one matching placeholder. Use `table` with positive `rows` and `columns` up to 512 cells, `picture` with one image input, or `comment` with `text`. Verify the affected paragraph or inserted object before saving.

[Example requests](../examples/office.md)

[Capability index](../capability-index.md)
