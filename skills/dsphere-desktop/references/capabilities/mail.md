# Local email drafts

Verify the recipient, subject, attachments and new file. For a provider draft, see [Outlook](outlook.md).

Use the [utility request and consent rules](../guidance/utility.md). See the [command contract](../contracts/mail.json) for exact field names, types and input counts.

|Operation inside command|Arguments and behavior|
|---|---|
|`mail-draft`|Create an unsent EML with to, subject, body and optional inputs for attachments.|

## Prepare a draft

Example `request`

```json
{"output":"review.eml","command":{"operation":"mail-draft","to":"reviewer@example.invalid","subject":"Review","body":"Draft for review."}}
```

Check the new file and its recipients before opening it in a mail client.

[Capability index](../capability-index.md)
