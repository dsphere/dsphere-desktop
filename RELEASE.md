# Release 1.0.4 - 2026-12-18

Production distribution: https://github.com/dsphere/dsphere-desktop

Platforms: macos-arm64

Built from source commit 43a060c (sourceDirty false, built 2026-12-18T05:46:14.025Z) and promoted with the source-owned channel packager (package-channel-release.mjs: test wrapper, then production for this repository's distribution). Gitee and GitHub carry identical programs and identical canonical content; only the installation and update references name their own repository first. The OSS release folder is https://dsphere-ai.oss-cn-hangzhou.aliyuncs.com/dsphere-desktop/releases/dsphere-desktop-macos-arm64-v1.0.4/

Changes since 1.0.3:
- Fast Mode can run a short sequence of planned steps in one call. Each step keeps its own permission check and result, and the sequence stops if the target changes.
- Desktop checks that a confirmation belongs to the current request and rejects late responses. It asks before Return sends a chat message.
- macOS handles focus changes more reliably when clicking in documents and menus. Long documents can keep using grouped steps when a label is shortened.
- Drag actions can follow a path. Supported keys can repeat, and agents must specify how to handle existing text before replacing it.
- Local diagnostics help trace connection and action failures without recording desktop content or raw requests.

Checks for this release:
- macos-arm64 has a sealed app with hardened runtime, identifier com.dsphere.desktop, cdhash c6c005c3731eb2a0865db3cdd53a855637e60f76 and an Apple notarization ticket.
- The selected programs and native manifest match across the candidate and both verified mirrors.

Known limits: The automated product test suites and interactive macOS acceptance checks were skipped for this release.

Program SHA-256:
- macos-arm64/DSphere Desktop.app/Contents/MacOS/dsphere-desktop 34c9e6fb41884df31a3d351a258810d9e06a472dd3665031d4a11d08ad567c07

The immutable tag is dsphere-desktop-macos-arm64-v1.0.4. The version pointer moves only after remote tag verification. Existing tags are preserved.
