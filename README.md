<p align="center"><b>English</b> | <a href="README.zh-CN.md">简体中文</a></p>

<p align="center">
  <a href="https://www.dsphereai.com/"><img src="docs/images/dsphere-logo.svg" alt="DSphere" height="48"></a>
</p>

<h1 align="center">DSphere Desktop</h1>

<p align="center">
  <b>Let your AI assistant work in desktop apps while you stay in control.</b><br>
  Choose a window, review what the assistant can see, and take over whenever you need to.
</p>

<p align="center">
  <a href="https://www.dsphereai.com/">Website</a> ·
  <a href="https://work.dsphereai.com/download/index.html">Download DSphere Browser</a> ·
  <a href="installation-guide.md">Installation and updates</a> ·
  <a href="RELEASE.md">Releases</a> ·
  <a href="LICENSE">MIT license</a>
</p>

<p align="center"><img src="docs/images/windows-control.png" width="544" alt="Windows top bar showing Step 3 · Edit cells in progress, with Take over and Stop"></p>

DSphere Desktop connects **DSphere Chat** and assistants such as **Codex, Claude Code and Cursor** to applications on your computer. The `dsphere-desktop` Skill teaches an assistant how to use the controls. Its local Model Context Protocol (MCP) server connects the assistant to the desktop service managed by DSphere Browser.

Use it to enter text in a document, check a dialog, or prepare a spreadsheet. For tasks in browser tabs, see [DSphere Agent](https://github.com/dsphere/dsphere-agent). The two tools can coexist.

## Quick start

1. Open [DSphere Browser](https://work.dsphereai.com/download/index.html), sign in and keep it running. You need an active **Flagship or Exclusive** plan.
2. Open **More → Install computer use** in the Agent side panel. Select the assistant you use and click **Connect Selected**. Follow the instructions for that client.
3. When the status shows **Ready**, open a blank document in Notepad on Windows or TextEdit on Mac. Put the cursor in the document.
4. Hide private content, then give your connected assistant this first task. Review any access request on your computer.

   > In the blank document I opened, type “Hello from DSphere” once. Check that it appears on its own line and stop. Leave the document open and unsaved.

**Already connected?** Skip to [your first task in Chat](#4-try-desktop-in-chat) or [session controls](#5-review-access-and-stop-a-session).

## Before you install

| What you need | Details |
| --- | --- |
| Windows | Windows x64. The Windows package includes Office support for Excel, Word and PowerPoint. |
| Mac | macOS 13 or later on Apple Silicon. Check Accessibility and Screen Recording permissions for the app identified by macOS. |
| Browser | DSphere Browser with the Agent extension running on the same computer. The browser manages the local desktop service. |
| Assistant | Use the built-in Chat after setup, or a compatible client with local stdio MCP support. Each outside client needs its own configuration. |

The [installation guide](installation-guide.md) also covers manual setup. If the in-browser installer is unavailable, copy this request to your assistant.

```text
Help me install or update dsphere-desktop using this guide:
https://github.com/dsphere/dsphere-desktop/blob/main/installation-guide.md
Check my operating system and current setup first. Show me the version and changes
before writing anything. Verify the connection without requesting desktop control.
```

## Illustrated user manual

The screenshots show the DSphere side panel with sample clients and connection states. Your list, model and version may differ.

### 1. Find the desktop installer

Open **More** at the bottom of the side panel. Choose the **monitor icon** highlighted below. In a narrow panel, the label may appear as **Install co…**. The nearby plug icon opens **Install MCP** for browser tasks.

<p align="center"><img src="docs/images/en-more.png" width="540" alt="More menu with the monitor icon for Install computer use outlined at the bottom left"></p>

### 2. Connect an assistant

The list starts with every client unchecked. Select only the clients you want to configure. The number on **Connect Selected** tells you how many clients will change. In this example, only Codex is selected.

<p align="center"><img src="docs/images/en-install.png" width="480" alt="Install computer use before setup, with Codex selected, Claude Code and Cursor unchecked, and Connect Selected (1) enabled"></p>

Click **Connect Selected**. DSphere checks the package, backs up client settings, installs the Skill and adds a local MCP entry. The browser can prepare or update its Native Agent helper if needed. If the installer asks you to reopen the assistant, start a new session or trust the server, follow the instruction for that client.

### 3. Check both connections

Open the installer again and click **Refresh**. There are two things to check.

- **Ready** at the top means the browser can reach the desktop service.
- **Connected** beside an assistant means its configuration is present. The **Active** badge identifies the installed copy the browser is using.

<p align="center"><img src="docs/images/en-ready.png" width="480" alt="Ready next to the Desktop version, with Connected and Active badges on the Codex row"></p>

To verify the outside assistant has loaded its tools, ask it to run this read-only check.

```text
Run dsdesktop_get_runtime_status, dsdesktop_list_instances and
dsdesktop_list_capabilities. Report the connected version and available tools.
Do not request a session, capture my screen or send input.
```

If several instances appear, tell the assistant which computer or browser session you intend to use. If none appear, see [troubleshooting](#troubleshooting).

### 4. Try Desktop in Chat

In the Agent side panel or Work portal, open **Chat** and select **Desktop**. Focus the empty message box and press **Tab** to insert the example. You can edit it before sending. On Mac, replace Notepad with TextEdit.

<p align="center">
  <img src="docs/images/en-chat.png" width="550" alt="DSphere Chat with Desktop selected and a Tab shortcut to insert an example prompt">
</p>

<p align="center"><img src="docs/images/en-draft.png" width="550" alt="After pressing Tab, Open Notepad and type Hello is editable and the Send button is enabled"></p>

Press **Enter** or click **Send** when ready. **Shift+Enter** adds a line. Desktop stays selected for follow-ups in this chat. Choose **Auto** to switch back. A new chat starts in Auto.

### 5. Review access and stop a session

Hide private content before sending a task. Window access covers the proposed windows. Desktop access can include newly opened apps on the primary display. If a remote provider is named, screenshots and interface text can go to that provider.

A connected outside assistant may immediately start a desktop task you explicitly requested. If a permission bar appears, check the **scope**, **destination**, and any request to launch or close apps.

Choose **Yes** to allow the displayed access for 15 minutes. **No**, **Esc**, or leaving the request unanswered for 60 seconds declines it. A change of provider requires another approval.

<p align="center"><img src="docs/images/en-active.png" width="550" alt="Active session showing the client, remaining time at the last check, one approved window and a red Stop button"></p>

#### Read the Windows top bar

The bar shows the current step and its status. If it covers part of an app, drag it by the area outside the buttons. After typing, **Verified** means the assistant checked that step. Saving the document is a separate step.

<p align="center"><img src="docs/images/en-windows-verified.png" width="544" alt="Step 2 · Type text marked Verified, with Take over and Stop still available"></p>

When a step needs your review, the same bar expands. For example, you may be asked to review access to an existing file, a cell overwrite, or a deletion. Check what will change, then choose **Confirm** or **Cancel**. Approval applies only to that step. The request cancels when the timer runs out.

If a save shows **Result unknown**, check the app and the destination file before retrying. The save may already have succeeded.

<p align="center"><img src="docs/images/en-windows-unknown.png" width="544" alt="Step 4 · Save marked Result unknown, with a reminder to check before retrying"></p>

- **Take over** pauses input. The bar changes to **You have control**. Click **Resume agent** when you want the assistant to continue.
- **Stop** ends control. You can also use the red **Stop** button in the installer’s status panel. Changes already made remain in the app.

<p align="center"><img src="docs/images/windows-paused.png" width="544" alt="Windows bar after takeover showing You have control, Resume agent and Stop"></p>

## More tasks to try

Start with the [capability guide](skills/dsphere-desktop/references/capabilities.md). If your installed version includes `references/capability-index.md`, look up an operation there to find its group guide and JSON contract. Availability depends on the connected runtime, OS permissions and installed apps.

| Goal | Example request |
| --- | --- |
| Review a dialog | “Read the options in the approved dialog. Explain what each does and wait for my choice.” |
| Prepare a table on Windows | “In the blank Excel workbook, put Item, Quantity and Price in A1 through C1. Read those cells back and leave the workbook unsaved.” |
| Check a document | “In this window, find the heading ‘Next steps’. Tell me the first item below it without changing the document.” |
| [Files and spreadsheets](skills/dsphere-desktop/references/capabilities.md#local-desktop-utilities) | “Create Inventory.xlsx in Documents with Item, Quantity and Price in row 1. Stop if the file exists.” |
| [PDFs and documents](skills/dsphere-desktop/references/capabilities.md#documents) | “Export the first page of the PDF I selected to a new PNG. Keep the original.” |
| [Explorer and Finder](skills/dsphere-desktop/references/capabilities.md#foreground-object-operations) | “List the visible CSV files in this folder. Tell me if the list is incomplete.” |

## Troubleshooting

| What you see | What to do |
| --- | --- |
| The assistant is missing from the list | Open the client once under the same user account and click **Rescan**. For an unlisted client, check [client setup](skills/dsphere-desktop/references/client-setup.en.md). |
| **Offline** after installation | Keep the browser open, check your sign-in and plan, then click **Refresh**. If the installer offers **Activate**, select the intended copy while no session is running. |
| **Ready**, but the assistant has no desktop tools | Reopen that client or start a new session as instructed. Check its `dsphere-desktop` MCP entry, then repeat the read-only check in step 3. |
| Screen capture or input fails on Mac | Review the [macOS permission steps](skills/dsphere-desktop/references/setup-macos.en.md) for the process macOS identifies. |
| Windows registration fails | Follow the [Windows setup checks](skills/dsphere-desktop/references/setup-windows.en.md) from your normal user account. Keep the previous working installation. |

For updates, finish any active session, reopen **Install computer use** and select the client marked for update. Check both connections again. For removal instructions, expand **Connection, updates and removal**.

## Packages and documentation

Windows and macOS share one `skills/dsphere-desktop/` folder. Their programs live side by side in `assets/native/windows-x64/` and `assets/native/macos-arm64/`. The extension installs or updates only the program for your platform.

Windows and Mac releases can advance independently. The links below identify the current version and immutable Git tag for each platform. Follow the [installation guide](installation-guide.md) to verify that tag before installing. `latest-version.json` is retained for older installers.

| Resource | Use |
| --- | --- |
| [Windows x64](latest-windows-x64.json) · [Apple Silicon](latest-macos-arm64.json) | Platform version and release tag |
| [Release notes](RELEASE.md) | Platform packages, checksums and release checks |
| [Skill](skills/dsphere-desktop/SKILL.md) · [Task guide](skills/dsphere-desktop/references/desktop-automation.en.md) | How the assistant observes, acts and checks results |
| [Data and consent](skills/dsphere-desktop/references/data-and-consent.md) | What the assistant can see and where it may send information |
| [GitHub](https://github.com/dsphere/dsphere-desktop) · [Gitee](https://gitee.com/dsphere/dsphere-desktop) | Official mirrors of the same releases |

## License

[MIT](LICENSE). The license includes the original Cua copyright notice. Third-party components retain their respective licenses.

## Current releases

Release platforms: windows-x64, macos-arm64

| Platform | Version | Package | Release notes |
| --- | --- | --- | --- |
| windows-x64 | 1.0.4 | [Skill](https://github.com/dsphere/dsphere-desktop/tree/dsphere-desktop-windows-x64-v1.0.4/skills/dsphere-desktop/) | [dsphere-desktop-windows-x64-v1.0.4](https://github.com/dsphere/dsphere-desktop/blob/dsphere-desktop-windows-x64-v1.0.4/RELEASE.md) |
| macos-arm64 | 1.0.4 | [Skill](https://github.com/dsphere/dsphere-desktop/tree/dsphere-desktop-macos-arm64-v1.0.4/skills/dsphere-desktop/) | [dsphere-desktop-macos-arm64-v1.0.4](https://github.com/dsphere/dsphere-desktop/blob/dsphere-desktop-macos-arm64-v1.0.4/RELEASE.md) |
