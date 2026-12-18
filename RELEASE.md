# Release 1.0.5 - 2026-12-18

Production distribution: https://github.com/dsphere/dsphere-desktop

Platforms: macos-arm64

Built from source commit d79052d (sourceDirty false, built 2026-12-18T09:41:26.135Z) and promoted with the source-owned channel packager (package-channel-release.mjs: test wrapper, then production for this repository's distribution). Gitee and GitHub carry identical programs and identical canonical content; only the installation and update references name their own repository first. The OSS release folder is https://dsphere-ai.oss-cn-hangzhou.aliyuncs.com/dsphere-desktop/releases/dsphere-desktop-macos-arm64-v1.0.5/

Changes since 1.0.4:
- Browser chat can request access to one open Codex window with your approval. If Desktop cannot identify a single eligible window, it stops before granting access.
- Desktop reports support for conversation windows when the browser connects. Compatible extensions can use that information to decide whether to show the App option without requesting desktop control.

Checks for this release:
- macos-arm64 has a sealed app with hardened runtime, identifier com.dsphere.desktop, cdhash 67c27e09bfba3f76a887c99568d69c36e54123c9 and an Apple notarization ticket.
- The selected programs and native manifest match across the candidate and both verified mirrors.

Known limits: Automated product tests and interactive macOS acceptance checks were skipped for this release.

Program SHA-256:
- macos-arm64/DSphere Desktop.app/Contents/MacOS/dsphere-desktop f7d94fabfc8afbdfcf14e941204d241fbfcb33142e48514dbcc4b0611fb5a673

The immutable tag is dsphere-desktop-macos-arm64-v1.0.5. The version pointer moves only after remote tag verification. Existing tags are preserved.
