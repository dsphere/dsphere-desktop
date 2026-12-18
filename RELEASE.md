# Release 1.0.4 - 2026-12-17

Production distribution: https://github.com/dsphere/dsphere-desktop

Platforms: windows-x64

Built from source commit b07c2e3 (sourceDirty false, built 2026-12-18T05:47:08.117Z) and promoted with the source-owned channel packager (package-channel-release.mjs: test wrapper, then production for this repository's distribution). Gitee and GitHub carry identical programs and identical canonical content; only the installation and update references name their own repository first. The OSS release folder is https://dsphere-ai.oss-cn-hangzhou.aliyuncs.com/dsphere-desktop/releases/dsphere-desktop-windows-x64-v1.0.4/

Changes since 1.0.3:
- Run several planned Fast Mode steps in one call and request shorter lists of controls.
- Expand Windows submenus, follow drag paths, and repeat keystrokes.
- Improve confirmation timing and detection of focused buttons before sensitive actions. Unanswered permission requests now return CONSENT_EXPIRED.
- Release held keys and mouse buttons after an interrupted session, and improve recovery when the desktop driver stops.
- Add private diagnostic logs for troubleshooting session and action failures.

Checks for this release:
- windows-x64 has a valid timestamped Authenticode signature from CN=数影星球（杭州）科技有限公司, O=数影星球（杭州）科技有限公司, L=杭州市, S=浙江省, C=CN (6E3ADA071638A2A1FE6DD7915F601B97B410D2B7).
- The selected programs and native manifest match across the candidate and both verified mirrors.

Known limits: no test-channel acceptance, Native Host registration from an installed package or live browser run is claimed for this release.

Program SHA-256:
- windows-x64/dsphere-desktop.exe 5500c793d73f795d38ecb106b8be0635c14c8cc7a1f0230ca2b422473779be0f

The immutable tag is dsphere-desktop-windows-x64-v1.0.4. The version pointer moves only after remote tag verification. Existing tags are preserved.
