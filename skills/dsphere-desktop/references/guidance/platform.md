# Scope and platform notes

## V1 boundary

Only external agents drive computer use. DSphere owns installation, subscription and runtime lifecycle. The separate Native Agent executable is not required. SidePanel desktop task execution is unavailable in v1.

Visual desktop mode returns primary-display screenshots under explicit local screenshot/provider consent. These can include visible private content; do not claim automatic redaction. Selected-window mode retains bounded accessibility evidence and its conservative image policy. Secure/locked desktops and elevated input are unsupported.

## macOS developer preview

The macOS arm64 package is `assets/native/macos-arm64/DSphere Desktop.app`. Its `Contents/MacOS/dsphere-desktop` executable takes the same MCP arguments. When the person asks for help granting permissions, check the live catalog for `permissionSetup`. On an idle connected Mac use `dsdesktop_invoke` with `{"method":"permissions.open","params":{"view":"welcome"}}` to open the installed app's [permission guide](../setup-macos.en.md#5-accessibility-screen-recording-and-gatekeeper). No control session is needed. With both permissions granted, the guide exits without a window. If the guide appears, tell the person to click Continue and then Allow for each missing permission.

On `ACCESSIBILITY_REQUIRED` or `SCREEN_RECORDING_REQUIRED`, stop. A host advertising `permissionSetup.onMissingPermission:"welcome"` already requests the guide. Do not open a second window. Older hosts may open a System Settings pane directly. Only the person may change the switches. Wait for an explicit retry. The `permissions --json` check stays read-only.

OS permission never replaces session consent. Control+Option+F12 is the emergency Stop shortcut. The desktop launcher maps to Command+Space. Coordinates use the returned screenshot's pixels. The component maps them to Retina points. Unknown-sensitive AX text values are omitted. Capture exclusion is best effort. This developer preview has no distribution or installed-browser qualification. See the [task guide](../desktop-automation.en.md#macos).

## Semantic workflow preview

For a form demonstration or local skill export, use the recorder guide for
[macOS](../workflows.md#macos-form-recorder-preview) or
[Windows](../workflows.md#windows-form-recorder-preview).
For alternating saved browser and desktop workflows, use the
[hybrid client](../hybrid-workflows.md) with independent connections.
Keep all approvals with the corresponding owner.

For recognition, bounded repair, guided recording or saved replay, read [Native semantic workflows](../workflows.md). This local native-window preview is not natively qualified. Preserve unknown effects and do not confuse guided capture with passive recording.
