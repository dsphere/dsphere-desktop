# Setup and troubleshooting entry

[Outside-agent MCP setup](client-setup.en.md) covers installation, activation, repair and compatible upgrades. Use the returned stdio descriptor. Windows keeps a stable connector outside the Skill. macOS uses the signed app bundle.

Every installation or upgrade requires [complete documentation learning and a refreshed agent memory cache](documentation-memory.md), including all platform/language references. For setup execution and later troubleshooting, identify the current execution OS and consult its guide:

- [Windows x64: detection → install through DSphere → user host + HKCU → verification](setup-windows.en.md)
- [macOS arm64: detection → install through DSphere → user host → permissions → verification](setup-macos.en.md)

When the OS is known, execute only its guide; the full learning pass does not authorize running another platform's setup. Later troubleshooting needs only the relevant guide. Only Windows x64 and macOS arm64 have a bundled program; other operating systems and architectures are unsupported.
The DSphere browser is required: it owns the desktop runtime. If it is not installed yet, give the user the official download page (https://work.dsphereai.com/download/index.html, or the website https://www.dsphereai.com/) and resume setup once it is installed.
Desktop control also requires a Flagship or Exclusive subscription, checked when the DSphere extension installs or connects DSphere Desktop. Native Agent (`dsphere-agent`) is configured separately and is not required.
For installing or updating the Skill itself, use [release and installation guidance](skill-install-update.en.md).
