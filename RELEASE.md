# Release 1.0.1 - 2026-12-14

Production distribution: https://github.com/dsphere/dsphere-desktop

Platforms: windows-x64

Built from source commit 222fdb1 (sourceDirty false, built 2026-12-15T03:17:51.217Z) and promoted with the source-owned channel packager (package-channel-release.mjs: test wrapper, then production for this repository's distribution). Gitee and GitHub carry identical programs and identical canonical content; only the installation and update references name their own repository first. The OSS release folder is https://dsphere-ai.oss-cn-hangzhou.aliyuncs.com/dsphere-desktop/releases/dsphere-desktop-windows-x64-v1.0.1/

Changes since 1.0.0:
- Use direct system and app APIs for supported tasks before requesting accessibility controls or screenshots.
- Add desktop tools for scoped file batches, recovery checkpoints, document conversion, PDF editing, local Office tasks and authorized service operations.
- Reuse session consent for routine checks and new files from supplied data. Keep separate review for existing files and sensitive actions.
- Show task progress and decisions in a draggable Windows control bar. Improve logo clarity at common display scaling levels.
- Improve Windows application launch checks, text entry and confirmation timing.

Checks for this release:
- windows-x64 has a valid timestamped Authenticode signature from CN=数影星球（杭州）科技有限公司, O=数影星球（杭州）科技有限公司, L=杭州市, S=浙江省, C=CN (6E3ADA071638A2A1FE6DD7915F601B97B410D2B7).
- The selected programs and native manifest match across the candidate and both verified mirrors.
- Clean Windows x64 build with pinned source and driver. Both Skill validators, all 148 Node tests and the Python release suite passed.
- 135 enabled Windows Rust checks passed with four opt-in tests skipped. The upgrade fixture was corrected separately to recognize the installed Windows connector.
- 116 extension runtime and installation checks passed.
- Verified the Windows Authenticode signature, timestamp, package manifest and signed executable digest.

Known limits: Windows x64 release only. Installed apps, devices, account permissions and supported providers determine availability. Live external services and hardware were not exercised.

Program SHA-256:
- windows-x64/dsphere-desktop.exe a525de5d757883357c021f1db283db7b34469298fe4bbc9d1280201cea93f2e7

The immutable tag is dsphere-desktop-windows-x64-v1.0.1. The version pointer moves only after remote tag verification. Existing tags are preserved.
