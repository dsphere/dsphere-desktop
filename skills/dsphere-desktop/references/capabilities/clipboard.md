# Clipboard

Check the destination and focus before copying or pasting. Treat existing clipboard data as private.

Use the [utility request and consent rules](../guidance/utility.md). See the [command contract](../contracts/clipboard.json) for exact field names, types and input counts.

|Operation inside command|Arguments and behavior|
|---|---|
|`clipboard-read`, `clipboard-write`|Read format text, files (names only), or image (new PNG output). Write text or inputs. One PNG or JPEG writes an image, other inputs write file references.|
|`clipboard-copy`, `clipboard-paste`|Use the existing selection or focus. Never paste into an interpreter, security prompt or secret field. Verify the effect separately.|

## Read selected clipboard text

Example `request`

```json
{"command":{"operation":"clipboard-read","format":"text"}}
```

Text reads return `text`. File reads return `files` with names only. Never include clipboard content in a status message.

[Capability index](../capability-index.md)
