# Office requests

## New files

Use one of these request objects with the [utility envelope](../guidance/utility.md) and a fresh output name. Confirm the returned file before reporting success.

```json
[
  {
    "root": "Documents",
    "output": "Report.xlsx",
    "command": {
      "operation": "workbook",
      "sheets": [
        {
          "name": "Orders",
          "rows": [
            [
              "Item",
              "Total"
            ],
            [
              "Sample",
              12
            ]
          ],
          "table": true
        }
      ]
    }
  },
  {
    "command": {
      "operation": "document",
      "paragraphs": [
        "Status report"
      ]
    },
    "output": "Report.docx"
  },
  {
    "command": {
      "operation": "slides",
      "slides": [
        "First slide"
      ]
    },
    "output": "Report.pptx"
  }
]
```

## Existing files

For a live [Office](../capabilities/office.md) inspection, pick one method supported by the catalog. Replace the placeholders with current authorized IDs.

```json
[
  {
    "method": "excel.range.inspect",
    "sessionId": "<session>",
    "params": {
      "target": "<window>",
      "sheet": "Orders",
      "address": "B5000",
      "proof": "persisted"
    }
  },
  {
    "method": "office.text.inspect",
    "sessionId": "<session>",
    "params": {
      "target": "<window>",
      "location": {
        "paragraph": 2
      },
      "proof": "live"
    }
  },
  {
    "method": "office.text.inspect",
    "sessionId": "<session>",
    "params": {
      "target": "<window>",
      "location": {
        "slide": 1,
        "shapeId": 3
      },
      "proof": "live"
    }
  }
]
```
