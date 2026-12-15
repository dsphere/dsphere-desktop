# Excel and spreadsheets

For creation, supply literal values or supported formulas and check the new file. For a live edit, use [Office](office.md) to choose the authorized route.

Use the [utility request and consent rules](../guidance/utility.md). See the [command contract](../contracts/excel.json) for exact field names, types and input counts.

|Operation inside command|Arguments and behavior|
|---|---|
|`csv-read`, `csv-export`|Read one input into rows. Write rows to a new CSV. Text starting with a formula prefix is escaped.|
|`workbook`|XLSX output. Supply sheets with name, rectangular rows and optional table. Literal cells or explicit formula objects such as `{"formula":"SUM(B2:B8)"}`. Supported functions SUM, COUNT, MIN, MAX and AVERAGE over one range.|

For `office-edit`, set `edit.kind` to `write` with `range` and literal `text`, or `formula` with `range` and a supported `formula` such as `SUM(A1:A5)`. Use one A1 cell for a write or formula. For `bold`, `sort`, `chart` and `pivot` supply a range. For `filter` include `criteria` too. Rectangles are limited to 4096 cells. Verify live changes before saving.

See [Excel verification](../windows-automation.md#excel-operations) and [examples](../examples/office.md).

[Capability index](../capability-index.md)
