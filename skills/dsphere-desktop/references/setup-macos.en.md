# macOS setup and troubleshooting

Use this page only on macOS with Apple Silicon. The complete Skill supplies the app `assets/native/macos-arm64/DSphere Desktop.app`, whose executable is `Contents/MacOS/dsphere-desktop`; Intel Macs are unsupported. First use, updates and offline recovery follow the steps below in order. Skip setup only for confirmed-online routine tasks without an update.

## Execution order

Installed, configured, registered and connected are separate states; a successful file copy is not a running connection. Tool availability and reading this file do not prove configuration is complete.

- First use with an installed Skill → [Outside-agent MCP setup](client-setup.en.md) covers installation, activation, repair and compatible upgrades. Use the returned stdio descriptor. Windows keeps a stable connector outside the Skill. macOS uses the signed app bundle.
- Skill update or relocation: [Skill installation and updates](skill-install-update.en.md), then steps 3–6 for the new location.
- Tools missing, an empty instance list or no runtime: step 1, then step 6. An empty agent list in the install sheet offers Rescan/setup guidance, not browser-only task execution.
- Failure at any step: report the actual error and step. Do not claim configured or prescribe a restart as a substitute.

## 1. Detect

1. `uname -m` must return `arm64`. On `x86_64`, `sysctl -in sysctl.proc_translated` returning 1 means Rosetta translation on Apple Silicon, which is `macos-arm64` too; otherwise the Mac is unsupported: report it and stop.
2. The DSphere browser must be installed and running with its extension. If it is not installed, give the user the official download page (`https://work.dsphereai.com/download/index.html`; if it cannot be found or opened, the website `https://www.dsphereai.com/`). Offer to open the page in their default browser and do so only if they agree. Never download or run an installer yourself, use any other address, or suggest another browser. Wait until they tell you it is installed, then continue.
3. If the `dsdesktop_` tools are already loaded, run the read-only checks of step 6. If they answer, setup is done.
4. With an installed Skill, `integrations native-host install --check` (step 3) reads back the registration without writing.

## 2. Install through the DSphere extension

Open More → Install computer use. Select only the intended agents. The sheet verifies eligibility and the release, installs the Skill and backs up client settings. Start the selected client to let Desktop register itself, then click Try Again. A restricted client needs the normal-user setup below. Native Agent stays independent.

Installation or activation refuses while desktop control is active: finish the session first. After installation, restart or reload each selected MCP client as the sheet says (quit and reopen it, start a new session, or Trust the server in its connector management), then go to step 5.

When the sheet reports that the program was copied but this browser couldn't make it runnable on this Mac, the person updates the DSphere browser and clicks Connect again. When macOS blocks the program because Apple can't verify it, see Gatekeeper in step 5.

The source branch produces unsigned developer packages; production signing and publication remain separate release gates. Never invent a release URL.

## 3. Register the Native host manually

[Outside-agent MCP setup](client-setup.en.md) covers installation, activation, repair and compatible upgrades. Use the returned stdio descriptor. Windows keeps a stable connector outside the Skill. macOS uses the signed app bundle.

```bash
node scripts/verify-package.mjs --platform macos-arm64
```

`DESKTOP_EXE` is the absolute path of the verified `assets/native/macos-arm64/DSphere Desktop.app/Contents/MacOS/dsphere-desktop`:

```bash
"$DESKTOP_EXE" integrations native-host install --check
"$DESKTOP_EXE" integrations native-host install
"$DESKTOP_EXE" integrations native-host install --check
```

The first `--check` is read-only and fails while no registration exists. A success prints one JSON line with `registered: true`, the `host` and its `manifestPath`; a failure prints a code and exits nonzero. The final `--check` must succeed.

This writes only the current user's desktop host manifest, `~/Library/Application Support/Dsphere/NativeMessagingHosts/com.dsphere.desktop.json`. macOS has no registry: the DSphere browser reads Native Messaging hosts from this folder. Never write the file yourself, never replace `com.dsworkspace.agent`, and never read, copy or modify anything inside the browser's signed app. Use the install sheet's connection retry or restart the browser to start a manually registered host.

## 4. Configure the MCP client manually

[Outside-agent MCP setup](client-setup.en.md) covers installation, activation, repair and compatible upgrades. Use the returned stdio descriptor. Windows keeps a stable connector outside the Skill. macOS uses the signed app bundle.

## 5. Accessibility, Screen Recording and Gatekeeper

After the first successful host registration, the installed app checks both permissions. If both are already granted, the guide exits without showing a window. This also applies to Quit & Reopen, manual launches, the interactive `permissions` command and agent requests. If a permission is missing, open the verified `DSphere Desktop.app` in this Skill to resume setup. Updates and ordinary connections skip the welcome window.

1. Choose **Continue**. Review **Device Control and Data Access** (Accessibility) and **Screen Recording**.
2. Choose **Allow** for a missing permission. In System Settings → Privacy & Security, enable DSphere Desktop yourself. If the app is missing, drag it from the floating guide to the list above and enable it. Use the copy in the guide when several installations share a name.
3. Return with the back arrow if needed. Repeat for the other permission under Screen & System Audio Recording (Screen Recording on older systems). Use **Check Again** if the switch has changed. Quit and reopen the app if macOS asks.
4. Final **Continue** is enabled only when both permissions are on. Closing setup leaves the installation intact. Desktop tasks still require session approval.

If a new session returns `ACCESSIBILITY_REQUIRED` or `SCREEN_RECORDING_REQUIRED`, stop. Hosts advertising `permissionSetup.onMissingPermission:"welcome"` already request the welcome window. Do not request a second launch. Tell the person to choose Continue and follow the steps above. Wait for an explicit retry.

For a walkthrough without a task, check the live outside-agent catalog on an idle connected Mac. When `permissionSetup` is present, call `dsdesktop_invoke` with `{"method":"permissions.open","params":{"view":"welcome"}}`. If both permissions are granted, no window is expected. The legacy `permissions.open` request with `params:{}` goes directly to the first missing pane, or opens nothing if access is complete. Use it only for direct settings navigation when advertised. No session ID, operation ID, path or URL is accepted.

The response gives `required` (`ACCESSIBILITY_REQUIRED`, `SCREEN_RECORDING_REQUIRED` or null) and `opened`. An accepted launch does not prove the user granted access. If the guide is unavailable or fails to open, direct the person to the installed app above. For a passive check use `"$DESKTOP_EXE" permissions --json` in the responsible launch context.

Developer builds may need the person's Gatekeeper approval: when macOS blocks the program because Apple can't verify it, they open System Settings → Privacy & Security, click Open Anyway next to “DSphere Desktop”, then retry in the install sheet. Production candidates must be signed and notarized. Never tell users to disable Gatekeeper, and never bypass it yourself (for example by removing quarantine).

## 6. Restart and verify read-only

Restart the selected external agent when its configuration reader requires it. A required browser restart waits for the person's save-work/full-restart confirmation; never kill their browser to complete setup.

Then run only the read-only checks, before requesting any local desktop consent:

1. Confirm the `dsphere-desktop` server and its `dsdesktop_` tools are loaded. If absent, ask the person to restart the agent; do not edit settings or reinstall.
2. `dsdesktop_list_instances`. With several instances, ask which one the person intends.
3. `dsdesktop_get_runtime_status` and `dsdesktop_list_capabilities` for that instance. Report subscription or permission problems.

Do not request a control session, take screenshots, launch applications or send input during this check. Browser and MCP reconnection must be verified independently from files on disk.

## Updates and relocation

The installed package contains one executable; runtime, driver and overlay processes use that same file concurrently. Do not move a live registered Skill folder or overwrite a running executable. Install a new release in a new folder, register and verify it (steps 3–6), and remove the old folder only after the new combination works. No update check or download is part of an ordinary desktop task. To obtain a release, read [Skill installation and updates](skill-install-update.en.md).

## Finish connecting an externally installed copy

[Outside-agent MCP setup](client-setup.en.md) covers installation, activation, repair and compatible upgrades. Use the returned stdio descriptor. Windows keeps a stable connector outside the Skill. macOS uses the signed app bundle. Complete local registration first. The browser confirms an existing host.

1. Run `integrations native-host prepare-connect`. This creates a local 24-hour request. Preparing again invalidates the old receipt.
2. Reopen the browser side panel. Check the Desktop version, channel and folder in Finish connecting. Close the active session first. The person clicks Connect. The browser checks the package, account and answering runtime.
3. Run `integrations native-host verify-connect` to verify the receipt. Keep the client setup descriptor and check MCP separately.

## Status and removal

More → Install computer use shows a local status snapshot. Refresh checks the runtime again. Export status report saves counts and version without task content. Stop works independently of subscription and revokes standing approval. On both platforms the top bar offers Yes and No. Yes lasts 15 minutes without saving permission. Dangerous actions always need separate confirmation.

Before removal, stop control and close the browser. From the verified copy run `integrations native-host uninstall --check` and confirm this is the registered copy. Only when removing this host is intended, run `integrations native-host uninstall`. This removes its matching user registration and manifest only. If Windows refuses the caller context, stop. Never edit browser registry keys by hand. Back up each client configuration. Remove only the matching Desktop server entry if it points to this copy. Retain any shared Skill still referenced by another client. Remove an unused copy only after checking its path and ownership. Preserve exports, local recovery records and any unresolved operation.
