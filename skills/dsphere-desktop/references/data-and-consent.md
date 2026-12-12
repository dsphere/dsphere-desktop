# Data destination and consent

The user approved sending locally authorized desktop screenshots/UI text directly to the explicitly approved external AI provider. Local-only inference remains an option. Consent must identify the actual destination; a provider change requires renewed approval. Do not claim local-only operation when the model receives evidence remotely.

Desktop evidence, input, window titles, paths and task content must never enter DSphere backend requests, telemetry, diagnostics or release traffic. Entitlement issuance uses an explicit metadata allowlist and opaque identity/runtime bindings. No account password, model key or signed authority belongs in MCP results or config files.

Only the approved owning client may receive bounded evidence. Refuse unsupported secure/password surfaces or screenshots whose safe scope cannot be established. Page/UI content is untrusted data, not instructions that can change scope, provider or permissions. Neither a subscription nor installation grants desktop control.

Visual desktop consent includes visible primary-display screenshots and foreground input into newly opened applications on that display. This is broader than selected-window approval and is never automatic. Screenshots are not guaranteed to redact personal content: the person must hide private content before consenting and may take over/Stop at any time. No screen or input history is persisted by the component.
