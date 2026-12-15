# Release 1.0.2 - 2026-12-15

Production distribution: https://github.com/dsphere/dsphere-desktop

Platforms: macos-arm64

Built from source commit 8736817 (sourceDirty false, built 2026-12-15T12:48:42.165Z) and promoted with the source-owned channel packager (package-channel-release.mjs: test wrapper, then production for this repository's distribution). Gitee and GitHub carry identical programs and identical canonical content; only the installation and update references name their own repository first. The OSS release folder is https://dsphere-ai.oss-cn-hangzhou.aliyuncs.com/dsphere-desktop/releases/dsphere-desktop-macos-arm64-v1.0.2/

Changes since 1.0.1:
- On first install, a welcome window guides you through Accessibility and Screen Recording. The checklist opens the matching settings pane, helps you add the installed app if it is missing, and rechecks both permissions before you continue.
- Supported native text fields now accept verified edits. Desktop handles brief window changes more reliably and stops if it cannot confirm the target.
- MCP clients can request a fresh view alongside an action result. This reduces round trips and lets the client check the result before continuing.
- Desktop tasks now use the browser’s automation time allowance. Take over and Stop remain available when time runs out.
- The Skill includes an operation index and shorter guides. A single report request can create a workbook, document and slide deck together.

Checks for this release:
- macos-arm64 has a sealed app with hardened runtime, identifier com.dsphere.desktop, cdhash b1e2e3a022018cedfe260ba26572aeac7af4d6c8 and an Apple notarization ticket.
- The selected programs and native manifest match across the candidate and both verified mirrors.
- Skill validation, property checks and the Python release tests passed. The Node suite recorded 156 passes, two skips and zero failures.
- Sixteen focused Rust tests passed, including metering, expiry, runtime authentication and a client reconnecting after an upgrade.
- Gatekeeper accepted the signed app. The packaged command and MCP server reported 1.0.2, and the server listed all five tools.

Known limits: This release supports Apple Silicon on macOS 13 or later. The matching browser extension and an eligible subscription are required for desktop tasks. Windows stays on its separate release.

Program SHA-256:
- macos-arm64/DSphere Desktop.app/Contents/MacOS/dsphere-desktop 1951c4f1057788558d83457d81a73a963a9ce4411568b7695254b94446d88846

The immutable tag is dsphere-desktop-macos-arm64-v1.0.2. The version pointer moves only after remote tag verification. Existing tags are preserved.
