# Release 1.0.0 - 2026-12-14

Production distribution: https://github.com/dsphere/dsphere-desktop

Platforms: macos-arm64

Built from source commit 202194b (sourceDirty false, built 2026-12-14T06:49:56.089Z) and promoted with the source-owned channel packager (package-channel-release.mjs: test wrapper, then production for this repository's distribution). Gitee and GitHub carry identical programs and identical canonical content; only the installation and update references name their own repository first. The OSS release folder is https://dsphere-ai.oss-cn-hangzhou.aliyuncs.com/dsphere-desktop/releases/dsphere-desktop-macos-arm64-v1.0.0/

Changes since the 0.0.1 development build:
- DSphere Desktop 1.0.0 brings the desktop Skill, MCP server and browser-managed native runtime to Apple Silicon Macs running macOS 13 or later.
- The local consent bar lets you approve desktop control, take over or stop a session. Sensitive actions require separate confirmation.
- The macOS download updates independently of the Windows package.

Checks for this release:
- macos-arm64 has a sealed app with hardened runtime, identifier com.dsphere.desktop, cdhash e3ba08a01c7e3c8fa2fe19de32d863c112a02b77 and an Apple notarization ticket.
- The selected programs and native manifest match across the candidate and both verified mirrors.
- Apple accepted the notarization with no reported issues. Gatekeeper accepted the stapled app as Notarized Developer ID.
- Native host registration, runtime startup, MCP discovery and shutdown passed with an isolated user directory.
- Skill validation and Python checks passed. Node reported 144 passes, one skip and no failures.

Known limits: Apple Silicon only. Desktop control requires a compatible DSphere browser, an eligible account, Accessibility and Screen Recording permissions, and local consent.

Program SHA-256:
- macos-arm64/DSphere Desktop.app/Contents/MacOS/dsphere-desktop c3e82d4703067a27d1bd790f2d180d547c37145f15d21f8fb24ed22ddc1f96bc

The immutable tag is dsphere-desktop-macos-arm64-v1.0.0. The version pointer moves only after remote tag verification. Existing tags are preserved.
