# Network status

Read link availability on this computer. A connected link cannot establish internet access, endpoint reachability or account access.

Use the [utility request and consent rules](../guidance/utility.md). See the [command contract](../contracts/network.json) for exact field names, types and input counts.

|Operation|Required command fields|Inputs|Output|
|---|---|---|---|
| `network-status` | — | 0 | — |

## Check the current link

Example `request`

```json
{"command":{"operation":"network-status"}}
```

Check the reported link state before planning a network task. A provider can still require separate authorization.

[Capability index](../capability-index.md)
