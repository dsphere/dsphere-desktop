# Release 1.0.5 - 2026-12-18

Production distribution: https://github.com/dsphere/dsphere-desktop

Platforms: windows-x64

Built from source commit d79052d (sourceDirty false, built 2026-12-18T09:46:09.499Z) and promoted with the source-owned channel packager (package-channel-release.mjs: test wrapper, then production for this repository's distribution). Gitee and GitHub carry identical programs and identical canonical content; only the installation and update references name their own repository first. The OSS release folder is https://dsphere-ai.oss-cn-hangzhou.aliyuncs.com/dsphere-desktop/releases/dsphere-desktop-windows-x64-v1.0.5/

Changes since 1.0.4:
- Finish Windows registration without restarting DSphere when the browser launcher has exited or Windows has reused its process ID. Desktop still verifies the user, session and caller before registering.
- Support registration from standard shells in Windows Terminal.
- Let browser chat propose an existing application window for local approval when exactly one window matches. The browser can now check for this support without requesting control.

Checks for this release:
- windows-x64 has a valid timestamped Authenticode signature from CN=数影星球（杭州）科技有限公司, O=数影星球（杭州）科技有限公司, L=杭州市, S=浙江省, C=CN (6E3ADA071638A2A1FE6DD7915F601B97B410D2B7).
- The selected programs and native manifest match across the candidate and both verified mirrors.

Known limits: no test-channel acceptance, Native Host registration from an installed package or live browser run is claimed for this release.

Program SHA-256:
- windows-x64/dsphere-desktop.exe 48fd49a7044d22428d7955d5b4b59e1dcdc862d1c9befecc5dbe7d7c26ef2fec

The immutable tag is dsphere-desktop-windows-x64-v1.0.5. The version pointer moves only after remote tag verification. Existing tags are preserved.
