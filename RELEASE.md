# Release 0.0.1 - 2026-12-12

Production distribution: https://github.com/dsphere/dsphere-desktop

Built from source commit 399c5f9 (sourceDirty false, built 2026-12-12T23:19:59.602Z) and promoted with the source-owned channel packager (package-channel-release.mjs: test wrapper, then production for this repository's distribution). Gitee and GitHub carry identical programs and identical canonical content; only the installation and update references name their own repository first. The same release is on Aliyun OSS: https://dsphere-ai.oss-cn-hangzhou.aliyuncs.com/dsphere-desktop/releases/dsphere-desktop-v0.0.1/

Changes since the initial release baseline:
- First production release of DSphere Desktop for Windows x64.
- Includes the native messaging host, MCP server and Skill for desktop sessions with local user consent.

Checks for this release:
- Each Windows program: Authenticode signature Valid, signer 6E3ADA071638A2A1FE6DD7915F601B97B410D2B7 (CN=数影星球（杭州）科技有限公司, O=数影星球（杭州）科技有限公司, L=杭州市, S=浙江省, C=CN), with a timestamp.
- The Windows x64 package passed verify-package.mjs on the candidate and both production trees.
- The Windows executable and native manifest match byte for byte across the candidate, test wrapper and both production trees.
- The release passed the Skill validators, the Node and Python release checks, and focused tests for the runtime, backend and extension.
- The Windows host checks covered management authorization, nonce replay, expiry, revocation and the separation between browser and MCP access.

Known limits: Windows x64 only. Desktop sessions require the compatible backend and an eligible subscription. Live browser registration, real account renewal, interactive desktop consent and takeover were not exercised in this release run.

Program SHA-256:
- windows-x64/dsphere-desktop.exe ecc1827f3dd1651646b5a662fa7356e1862bdf034ac1ccd44e26fcc931f3101d

The immutable tag is dsphere-desktop-v0.0.1. The version pointer moves only after remote tag verification. Existing tags are preserved.
