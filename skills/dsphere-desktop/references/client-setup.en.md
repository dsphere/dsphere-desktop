# Connect an outside agent to DSphere Desktop

Use this for a requested install, repair or upgrade of a trusted, verified release. Keep the channel and Skill folder name together. The server name is `dsphere-desktop` or `dsphere-desktop`. Leave `dsphere-agent` and its configuration alone.

## Check the package and OS registration

From the installed Skill directory run `node scripts/setup-mcp.mjs --check`. It verifies the release files, checks the user registration without writing and checks the stdio executable. A missing registration or transport can be installed with `node scripts/setup-mcp.mjs --confirmed` after approval. The helper uses the bundled executable's native-host installer and reads the result back. Run the check again. Preserve the old copy on any failure.

- If the Windows client is packaged, restricted or running as another user, have the person run the confirmed command from the verified directory in their own normal desktop session. Never attempt alternative registry writes. Use the returned descriptor. A sandbox result alone is insufficient.
- `REGISTRATION_NOT_VERIFIED` requires inspection. When the person explicitly chooses a different verified copy, run `node scripts/setup-mcp.mjs --switch` there while idle. Stop for a conflicting manifest or a failed check.
- Windows keeps a compatible stdio copy under the sibling `.dsphere-desktop-connect` directory. The browser runs the selected Skill. macOS uses the signed app bundle. Do not substitute a guessed executable, use an HTTP server, or overwrite a running file.

## Register the MCP entry

Read the helper's `descriptor`. Use its exact name, absolute command and argument array `["mcp","serve","--stdio"]`. In Codex, inspect with `codex mcp get <descriptor.name>`. If absent use `codex mcp add <descriptor.name> -- "<descriptor.command>" mcp serve --stdio` with the actual returned values. For Claude Code, Cursor, OpenCode and other clients use their local stdio settings or CLI. No environment variables are needed. Back up the settings, keep a matching entry, and preserve unrelated servers, trust flags and custom options. Migrate only one unambiguous verified legacy entry for this channel. Stop on ambiguous, disabled or pinned entries. Read back the entry and reload it only if the client needs it.

## Verify separately

In DSphere choose Try Again, or use the OS guide's Finish Connecting steps after registration. Check the active copy and release. In the intended outside agent verify the loaded tools with `dsdesktop_list_instances`, `dsdesktop_get_runtime_status` and `dsdesktop_list_capabilities`. Confirm the instance and expected version. Report pending if the result is missing or ambiguous. Do not request control, capture the screen or send input during installation.

Update while idle. On Windows, the installer keeps running executables intact and may stage a new connector under its SHA-256. Compare the command with the latest verified descriptor and reload the client when it changes. A different Skill root or stale connector can disable task launch and omit Office methods. Check the loaded gateway schema as well as the live catalog. Keep the previous package until both checks pass. Never replay a task to check the upgrade.
