# Release 1.0.2 - 2026-12-15

Production distribution: https://github.com/dsphere/dsphere-desktop

Platforms: windows-x64

Built from source commit 0caf1ac (sourceDirty false, built 2026-12-15T12:45:39.363Z) and promoted with the source-owned channel packager (package-channel-release.mjs: test wrapper, then production for this repository's distribution). Gitee and GitHub carry identical programs and identical canonical content; only the installation and update references name their own repository first. The OSS release folder is https://dsphere-ai.oss-cn-hangzhou.aliyuncs.com/dsphere-desktop/releases/dsphere-desktop-windows-x64-v1.0.2/

Changes since 1.0.1:
- Read and update supported Excel, Word and PowerPoint documents in the background on Windows. Visible review still checks the exact document and window.
- Improve PowerPoint slide verification and distinguish complete control scans from partial results.
- Speed up Windows utility checks and return fresh evidence for supported desktop actions.
- Match the Windows connector to the installed host and organize capability guides by task.

Checks for this release:
- windows-x64 has a valid timestamped Authenticode signature from CN=数影星球（杭州）科技有限公司, O=数影星球（杭州）科技有限公司, L=杭州市, S=浙江省, C=CN (6E3ADA071638A2A1FE6DD7915F601B97B410D2B7).
- The selected programs and native manifest match across the candidate and both verified mirrors.
- Built Windows x64 from a clean checkout with the pinned driver and verified all 27 capability groups.
- Both Skill validators passed. The Node suite passed 157 tests with one skipped, and the Python release suite passed.
- Passed 156 focused Windows runtime tests with seven opt-in cases skipped.
- Verified the signed executable and release package against the candidate manifest.

Known limits: Background Office operations require a supported desktop Office application and the exact document already open. Visible review requires a visible document window.

Program SHA-256:
- windows-x64/dsphere-desktop.exe 03634f3cbee94e2b0cb9bcd316a819172adf0456fcb5f825c932a8ee7d7a4f55

The immutable tag is dsphere-desktop-windows-x64-v1.0.2. The version pointer moves only after remote tag verification. Existing tags are preserved.
