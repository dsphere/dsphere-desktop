# DSphere Desktop Skill installation and updates

[Outside-agent MCP setup](client-setup.en.md) covers installation, activation, repair and compatible upgrades. Use the returned stdio descriptor. Windows keeps a stable connector outside the Skill. macOS uses the signed app bundle.

The preferred path is the DSphere extension: side panel → More → Install computer use ([Windows](setup-windows.en.md) / [macOS](setup-macos.en.md), step 2). It checks the subscription, verifies the package, backs up each client's MCP configuration, installs the Skill and requests self-registration when the MCP client starts. Use the manual route below only when the person asks for it or the extension cannot install.

Official sources of the same releases:

- OSS packages: `https://dsphere-ai.oss-cn-hangzhou.aliyuncs.com/dsphere-desktop/` with `latest-<platform>.json`, `releases/<tag>/release-index.json`, `releases/<tag>/<tag>-<platform>.zip` and `latest/dsphere-desktop-<platform>.zip`
- Git repository: `https://github.com/dsphere/dsphere-desktop.git`, branch `main`, version pointer `https://raw.githubusercontent.com/dsphere/dsphere-desktop/main/latest-version.json`
- other Git mirror: `https://gitee.com/dsphere/dsphere-desktop.git`, branch `master`, version pointer `https://gitee.com/dsphere/dsphere-desktop/raw/master/latest-version.json`
- skill ID: `dsphere-desktop`; tag: `dsphere-desktop-<platform>-v<version>` / `dsphere-desktop-v<version>`; platforms: `windows-x64`, `macos-arm64`

Both mirrors carry the same programs. Read the pointer from the release branch and only download from the immutable tag it names.

## When to check

Check the version pointer only during first-time installation, an explicit Skill version/update request, connection diagnostics, or setup. No update check or download is part of an ordinary desktop task, and never rewrite the Skill silently in the background.

## Install

1. Read OSS `latest-<platform>.json` first, then the same file beside the listed Git pointers on the fastest available mirror. Only if the file is absent, fall back to `latest-version.json` and check platform membership in the release index or tagged manifest. Require exactly `version` (stable SemVer) and `tag` (one of the exact names above for this platform and version).
2. Download only this platform's package for that immutable tag:
   - OSS: read `releases/<tag>/release-index.json`; require its `skillName` `dsphere-desktop`, `version` and `tag` to match the pointer. Download `releases/<tag>/<tag>-<platform>.zip` and require its size and SHA-256 to equal `packages.<platform>` in the index. `latest/dsphere-desktop-<platform>.zip` follows the newest release; install it only when it matches that same index entry. Extract into a new, empty folder; the archive holds `skills/dsphere-desktop/`.
   - Git: `git clone --depth 1 --filter=blob:none --no-checkout --branch <tag> <repository> <download-directory>`, then `git -C <download-directory> sparse-checkout set --no-cone 'skills/dsphere-desktop/' '!skills/dsphere-desktop/assets/native/*/' 'skills/dsphere-desktop/assets/native/<platform>/'` and `git -C <download-directory> checkout`. Never install mutable `main` or `master`, an arbitrary repository, or an arbitrary tag.
3. Verify the downloaded `skills/dsphere-desktop/`: `node scripts/verify-package.mjs --platform <platform>` in that folder must exit 0. It checks `SKILL.md` against `assets/release-channel.json` (a `dsphere-desktop` package is the production channel; refuse a package whose name and channel disagree), this platform's executable against `assets/native/manifest.json` (other platforms' folders may be absent), and every file against `assets/promotion-manifest.json`. `SKILL.md` `metadata.version` must equal the pointer's `version`. On any failure, keep the current installation and report the error.
4. Show the version, source and change summary. Write only after explicit user confirmation.
5. Back up: keep the previous verified Skill folder and each client's MCP configuration. Install the verified folder into a new location in the client's supported Skill directory; never move a live registered Skill folder or overwrite a running executable. Installation or activation refuses while desktop control is active: finish the session first.
6. Follow [outside-agent setup](client-setup.en.md) and use the returned descriptor. For platform details see [Windows](setup-windows.en.md) / [macOS](setup-macos.en.md), steps 3–4 (`integrations native-host install`, then the MCP entry `dsphere-desktop` with `mcp serve --stdio`). Never overwrite an existing Native Agent entry or `com.dsworkspace.agent`.
7. Restart: reload the client's Skill catalog and restart the client when its configuration reader requires it. A browser restart waits for the person's save-work/full-restart confirmation; never kill their browser or a running program.
8. Verify the connection with the read-only checks of the setup guide (`dsdesktop_list_instances`, `dsdesktop_get_runtime_status`, `dsdesktop_list_capabilities`). Remove the old folder only after this succeeds.

## Documentation learning after every installation or upgrade

After verifying the installed package, follow [documentation learning and agent memory](documentation-memory.md): read all bundled documentation and references completely, including every platform/language guide, then rebuild your own versioned cache outside the Skill package. This is required for every installation, reinstallation and upgrade, not just the first use. Report coverage and whether memory is durable or session-only; incomplete reading must not be reported as complete. Execute only the current platform's setup.

## Update

Read the installed `metadata.version` from `SKILL.md` and compare it with the pointer's `version` using SemVer:

- If the installed version is equal to or newer than the latest release, keep it and do not reinstall.
- If the remote version is newer, show the current version, target version and change summary, then ask whether to upgrade.
- Without confirmation, do not write files, remove the installed version or change MCP.
- If the pointer is invalid, the tag is absent, or the Skill shape/version is invalid, keep the current version and report a recoverable error. Do not fall back to a branch or an unverified copy.
- Never downgrade silently. Installed newer copies require an explicit supported downgrade or reinstall requested by the person; never silently delete user data or Native Agent state.

The browser runs the Skill. Windows clients use the compatible stdio copy outside the Skill. Keep the previous verified Skill until both the browser and MCP client are verified. Package replacement alone is not activation: browser and MCP reconnection must be verified independently from files on disk.

## Channel consistency

The same version has the same Skill tree in OSS and in both Git mirrors. Release tags and release objects are immutable: they are never moved or overwritten. A rollback repoints only the desktop release pointers to a previously verified release; it never moves a tag. Every channel requires user confirmation before installation or update.
