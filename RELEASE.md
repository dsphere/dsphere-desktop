# Release 1.0.1 - 2026-12-14

Production distribution: https://github.com/dsphere/dsphere-desktop

Platforms: macos-arm64

Built from source commit ea53926 (sourceDirty false, built 2026-12-15T03:25:37.734Z) and promoted with the source-owned channel packager (package-channel-release.mjs: test wrapper, then production for this repository's distribution). Gitee and GitHub carry identical programs and identical canonical content; only the installation and update references name their own repository first. The OSS release folder is https://dsphere-ai.oss-cn-hangzhou.aliyuncs.com/dsphere-desktop/releases/dsphere-desktop-macos-arm64-v1.0.1/

Changes since 1.0.0:
- DSphere Desktop now tries system and app APIs first for supported Mac tasks, including files, Finder, Terminal and Office documents. When those APIs cannot handle a task, it tries Accessibility controls before requesting a screenshot.
- You can open a named app, create a new file or check its status during an approved session. Sensitive actions still require separate confirmation.
- Permission setup opens the first missing privacy pane in System Settings. You control the Accessibility and Screen Recording switches.
- The Mac app now uses the DSphere Agent icon.

Checks for this release:
- macos-arm64 has a sealed app with hardened runtime, identifier com.dsphere.desktop, cdhash 604ae5689212c4dbc6edd1eeb18f90a9f5bf5dd4 and an Apple notarization ticket.
- The selected programs and native manifest match across the candidate and both verified mirrors.
- Apple notarization, stapled ticket validation and Gatekeeper assessment passed. macOS verified the Apple Events entitlement. The packaged icon matches the source.
- Skill validation and Python tests passed. The Node suites reported 148 passes, one skip and no failures.
- The signed MCP client listed five tools and read the status and capabilities of an existing browser runtime. That runtime advertised API-first operations, Finder, Terminal and Office support.

Known limits: Interactive acceptance on this signed build remains outstanding for browser registration and reconnection, macOS permissions, the driver and overlay running together, local consent, takeover, Stop, sign-out, plan expiry and update blocking during active control. Live app workflows and performance gains have not been verified.

Program SHA-256:
- macos-arm64/DSphere Desktop.app/Contents/MacOS/dsphere-desktop 2e471e1762724d9fb0576cba8e6819c216d0b3a72ffe39b09708126220ca847d

The immutable tag is dsphere-desktop-macos-arm64-v1.0.1. The version pointer moves only after remote tag verification. Existing tags are preserved.
