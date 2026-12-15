# Printers and scanners

Check the selected queue or scanner. Scanning requires a supported local WIA or Image Capture device and writes a new PNG. Verify the new file or print job.

Use the [utility request and consent rules](../guidance/utility.md). See the [command contract](../contracts/devices.json) for exact field names, types and input counts.

|Operation inside command|Arguments and behavior|
|---|---|
|`printers`, `print`, `print-jobs`|List queues. Supply printer for job lookup or printing one TXT, PNG, JPEG or PDF input. Submission requires separate verification.|

|Operation|Required command fields|Inputs|Output|
|---|---|---|---|
| `scanners` | — | 0 | — |
| `scan` | `device` | 0 | png |

## Find a queue

Example `request`

```json
{"command":{"operation":"printers"}}
```

Use an exact queue name for `print-jobs`. A queued job can still fail.

[Capability index](../capability-index.md)
