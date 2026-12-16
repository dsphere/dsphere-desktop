# Release 1.0.3 - 2026-12-16

Production distribution: https://github.com/dsphere/dsphere-desktop

Platforms: macos-arm64

Built from source commit 5d54059 (sourceDirty false, built 2026-12-16T11:02:10.303Z) and promoted with the source-owned channel packager (package-channel-release.mjs: test wrapper, then production for this repository's distribution). Gitee and GitHub carry identical programs and identical canonical content; only the installation and update references name their own repository first. The OSS release folder is https://dsphere-ai.oss-cn-hangzhou.aliyuncs.com/dsphere-desktop/releases/dsphere-desktop-macos-arm64-v1.0.3/

Changes since 1.0.2:
- Fast Mode runs a one-time desktop task without saving a workflow. You can also share one approved window live and pause the task to give a correction.
- The macOS permission guide refreshes the status of Accessibility and Screen Recording and stays closed when both are already granted.
- Desktop checks which window will receive a click and handles brief focus changes when opening an app from Chat.
- File dialogs can select an exact visible file before switching to path entry. Chat document actions check the active editor and can read back the result.

Checks for this release:
- macos-arm64 has a sealed app with hardened runtime, identifier com.dsphere.desktop, cdhash 3ea7ef802e1475cf30fe9d56edba51ea83f2f02e and an Apple notarization ticket.
- The selected programs and native manifest match across the candidate and both verified mirrors.

Known limits: The automated test suites and interactive macOS acceptance checks were skipped for this release.

Program SHA-256:
- macos-arm64/DSphere Desktop.app/Contents/MacOS/dsphere-desktop dc3a6aab9606dff98fc55ed4bf80a25113c159346362ee22e461255f58dba1d5

The immutable tag is dsphere-desktop-macos-arm64-v1.0.3. The version pointer moves only after remote tag verification. Existing tags are preserved.
