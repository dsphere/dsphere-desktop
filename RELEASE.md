# Release 1.0.0 - 2026-12-13

Production distribution: https://github.com/dsphere/dsphere-desktop

Platforms: windows-x64

Built from source commit 34a0652 (sourceDirty false, built 2026-12-14T07:02:23.528Z) and promoted with the source-owned channel packager (package-channel-release.mjs: test wrapper, then production for this repository's distribution). Gitee and GitHub carry identical programs and identical canonical content; only the installation and update references name their own repository first. The OSS release folder is https://dsphere-ai.oss-cn-hangzhou.aliyuncs.com/dsphere-desktop/releases/dsphere-desktop-windows-x64-v1.0.0/

Changes since 0.0.1:
- Keep active desktop sessions running across valid subscription renewals while respecting consent expiry, inactivity and Stop.
- Use the top control bar for Windows confirmations and display a violet cursor during tasks.
- Improve accessibility reads for large Excel windows and report clicks that change foreground applications as requiring a fresh check.
- Include built-in Office automation for Excel, Word and PowerPoint on Windows x64.
- Wait briefly for the local clock to reach the start of a newly issued browser grant when the clocks differ slightly.

Checks for this release:
- windows-x64 has a valid timestamped Authenticode signature from CN=数影星球（杭州）科技有限公司, O=数影星球（杭州）科技有限公司, L=杭州市, S=浙江省, C=CN (6E3ADA071638A2A1FE6DD7915F601B97B410D2B7).
- The selected programs and native manifest match across the candidate and both verified mirrors.
- Passed 94 enabled Rust checks covering the runtime, session lifecycle, MCP transport and Windows observations in a serial run.
- Passed 25 extension runtime checks and 32 desktop installation checks.
- Passed both Skill validators, 145 Node tests and the Python release suite.

Known limits: Windows x64 only. Desktop control requires DSphere Browser, a qualifying subscription and local consent. For large Excel workbooks the accessibility tree can be partial.

Program SHA-256:
- windows-x64/dsphere-desktop.exe 7f58c086673de76f4327ed5117fd3f9eab132ef37760ca45670f8e92f4fe7b09

The immutable tag is dsphere-desktop-windows-x64-v1.0.0. The version pointer moves only after remote tag verification. Existing tags are preserved.
