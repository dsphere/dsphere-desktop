<p align="center"><a href="README.md">English</a> | <b>简体中文</b></p>

<p align="center">
  <a href="https://www.dsphereai.com/"><img src="docs/images/dsphere-logo.svg" alt="DSphere" height="48"></a>
</p>

<h1 align="center">DSphere Desktop</h1>

<p align="center">
  <b>让 AI 助手操作桌面应用，你可以随时接管。</b><br>
  选择要操作的窗口，核对助手能看到的内容，再决定是否授权。
</p>

<p align="center">
  <a href="https://www.dsphereai.com/">官网</a> ·
  <a href="https://work.dsphereai.com/download/index.html">下载 DSphere 浏览器</a> ·
  <a href="installation-guide.md">安装与更新指南</a> ·
  <a href="RELEASE.md">版本与发布记录</a> ·
  <a href="LICENSE">MIT 许可证</a>
</p>

<p align="center"><img src="docs/images/zh-CN-windows-control.png" width="544" alt="Windows 顶部控制条显示第 3 步正在编辑单元格，右侧可接管或停止"></p>

通过 DSphere Desktop，你可以在 **DSphere 内置对话**中，或通过 **Codex、Claude Code、Cursor** 等助手操作电脑上的应用。`dsphere-desktop` Skill 告诉助手如何操作和核对结果，本机的 MCP 服务负责把助手连接到 DSphere 浏览器管理的桌面服务。

你可以让助手在文档中输入文字、查看对话框选项或整理表格。要操作浏览器标签页，请参阅 [DSphere Agent](https://github.com/dsphere/dsphere-agent)。两者可以同时安装。

## 快速开始

1. 打开 [DSphere 浏览器](https://work.dsphereai.com/download/index.html)，登录后保持浏览器运行。请确认所在组织的**旗舰版或专属版**订阅有效。
2. 在 Agent 侧边栏打开 **更多 → 安装电脑操作**，勾选要使用的助手，点击 **连接所选**，按提示完成设置。
3. 看到 **就绪** 后，在 Windows 记事本或 Mac 文本编辑中打开一个空白文档，把光标放在文档内。
4. 先隐藏私人内容，再将下面的任务发给已连接的助手。如出现授权请求，请在电脑上核对范围和信息接收方。

   > 在我打开的空白文档中输入一行“你好，DSphere”，只输入一次。确认文字已经显示后就停止，保持文档打开，不要保存。

**已经连接好了？** 可以直接查看[如何在对话中使用桌面模式](#4-在对话中使用桌面模式)或[如何授权和停止操作](#5-核对授权并随时停止)。

## 安装前准备

| 项目 | 要求 |
| --- | --- |
| Windows | Windows x64。Windows 版支持操作 Excel、Word 和 PowerPoint。 |
| Mac | 搭载 Apple 芯片的 Mac，系统为 macOS 13 或更新版本。请核对系统提示中对应应用的辅助功能和屏幕录制权限。 |
| 浏览器 | 在同一台电脑上运行带 Agent 扩展的 DSphere 浏览器。浏览器负责管理本机桌面服务。 |
| AI 助手 | 完成安装后，可以使用内置对话，也可以使用支持本地 stdio MCP 的外部客户端。每个外部客户端都要单独配置。 |

如果无法通过浏览器安装，可以把下面的请求复制给助手，按[安装与更新指南](installation-guide.md)操作。

```text
请根据以下指南帮我安装或更新 dsphere-desktop。
https://github.com/dsphere/dsphere-desktop/blob/main/installation-guide.md
先检查操作系统和现有配置。写入前告诉我要安装的版本和改动，等我确认。
完成后只验证连接，不申请桌面控制权限。
```

## 图解使用手册

以下截图使用 DSphere 侧边栏的实际界面组件和示例数据。你的客户端列表、模型和版本号可能有所不同。

### 1. 找到安装入口

点击侧边栏底部的 **更多**，选择下图紫框标出的**显示器图标**。面板较窄时，“安装电脑操作”可能显示为“安装电脑…”。旁边带插头图标的“安装 MCP”用于配置浏览器任务。

<p align="center"><img src="docs/images/zh-CN-more.png" width="540" alt="更多菜单，左下角的安装电脑操作入口已用紫框标出"></p>

### 2. 连接指定的助手

首次打开时，所有客户端都未勾选。只勾选你希望配置的客户端。**连接所选** 按钮上的数字表示本次要配置的客户端数量。下图只选择了 Codex。

<p align="center"><img src="docs/images/zh-CN-install.png" width="480" alt="安装电脑操作面板，已勾选 Codex，未勾选 Claude Code 和 Cursor，底部显示连接所选（1）"></p>

点击 **连接所选**。浏览器会校验安装包、备份客户端设置、安装 Skill 并添加本地 MCP 配置，必要时会自动安装或更新 Native Agent。如果界面提示重新打开客户端、新建会话或信任服务，请按该客户端的提示操作。

### 3. 检查浏览器和助手是否都已连接

重新打开安装面板，点击 **刷新**，分别查看两处状态。

- 顶部显示 **就绪**，表示浏览器可以连接到本机桌面服务。
- 助手旁的 **已连接** 表示客户端已有相应配置。**使用中** 标出浏览器当前使用的安装副本。

<p align="center"><img src="docs/images/zh-CN-ready.png" width="480" alt="顶部显示就绪及版本号，Codex 右侧显示已连接和使用中"></p>

要确认外部助手已加载桌面工具，可以把下面的只读检查发给它。

```text
请调用 dsdesktop_get_runtime_status、dsdesktop_list_instances 和
dsdesktop_list_capabilities，报告已连接的版本和可用工具。
不要申请桌面会话、截屏或发送键盘鼠标输入。
```

如果出现多个实例，请明确告诉助手要用哪台电脑或哪个浏览器会话。如果没有在线实例，请看[常见问题](#常见问题)。

### 4. 在对话中使用桌面模式

在 Agent 侧边栏或 Work 门户打开 **对话**，选择 **桌面**。点击空白输入框，按 **Tab** 即可填入下图中的示例。填入后可以继续编辑，消息不会自动发出。Mac 用户可以把“记事本”改为“文本编辑”。

<p align="center">
  <img src="docs/images/zh-CN-chat.png" width="550" alt="DSphere 对话已选择桌面模式，输入框提示按 Tab 填入示例">
</p>

<p align="center"><img src="docs/images/zh-CN-draft.png" width="550" alt="按 Tab 后示例成为可编辑的草稿，右下角的发送按钮已可用"></p>

确认内容后按 **Enter** 或点击 **发送**。按 **Shift+Enter** 可以换行。在当前对话中继续提问时，桌面模式会保留。点击 **自动** 可以切回自动模式。新对话默认使用自动模式。

### 5. 核对授权并随时停止

发送任务前先隐藏私人内容。窗口授权仅限列出的窗口。桌面授权可能覆盖主屏幕上新打开的应用。如果接收方是远程模型提供方，截图和界面文字可能会发送给该提供方。

已连接的外部助手可能会直接开始你明确要求的桌面任务。如出现授权条，请核对**操作范围、信息接收方**和是否允许启动或关闭应用。

选择 **是（Yes）** 可在 15 分钟内允许所列操作。选择 **否（No）**、按 **Esc** 或 60 秒内未作选择都会拒绝请求。更换接收方需要重新授权。

<p align="center"><img src="docs/images/zh-CN-active.png" width="550" alt="控制中面板显示客户端、上次检查时的剩余时间、授权窗口数量以及红色停止按钮"></p>

#### 看懂 Windows 顶部控制条

控制条显示当前步骤和执行状态。若挡住了应用内容，可以拖动按钮以外的区域移动它。输入文字后，**已验证** 表示这一步的效果已经核实。保存文件是另一个步骤。

<p align="center"><img src="docs/images/zh-CN-windows-verified.png" width="544" alt="第 2 步输入文字已验证，仍可接管或停止"></p>

访问已有文件、覆盖单元格或删除内容时，控制条可能会展开。核对操作对象和影响后，选择 **确认** 或 **取消**。倒计时结束会自动取消。确认只对当前操作有效。

如果保存时显示 **结果未知**，先检查应用中的保存状态和目标文件，再决定是否重试，以免重复写入。

<p align="center"><img src="docs/images/zh-CN-windows-unknown.png" width="544" alt="第 4 步保存结果未知，提示先检查操作结果"></p>

- 点击 **接管（Take over）** 可暂停助手输入。控制条会显示 **You have control**。准备好后，点击 **继续操作（Resume agent）**。
- 点击 **停止（Stop）** 可结束控制。也可以点击安装面板中的红色 **停止** 按钮。已经完成的修改会保留。

<p align="center"><img src="docs/images/windows-paused.png" width="544" alt="接管后的 Windows 控制条，显示继续操作和停止按钮"></p>

## 还可以这样用

从[能力指南](skills/dsphere-desktop/references/capabilities.md)选择任务。若所装版本包含 `references/capability-index.md`，可按操作名查找对应的分组指南和 JSON 参数说明。实际可用的操作取决于当前连接、系统权限和已安装的应用。

| 目标 | 可以直接发给助手的示例 |
| --- | --- |
| 查看对话框 | “读一下已授权对话框里的选项，解释每项的作用，等我选择。” |
| 在 Windows 上准备表格 | “在空白 Excel 工作簿的 A1、B1、C1 中依次填入商品、数量、单价。读回这三个单元格核对，不要保存。” |
| 检查文档 | “在当前窗口找到‘下一步’这个标题，告诉我下面的第一项内容，不要修改文档。” |
| [文件和表格](skills/dsphere-desktop/references/capabilities.md#local-desktop-utilities) | “在文稿目录新建库存表，第一行写入商品、数量、单价。如有同名文件请停止。” |
| [PDF 和文档](skills/dsphere-desktop/references/capabilities.md#documents) | “把我指定的 PDF 第 1 页导出为新的 PNG 文件，保留原文件。” |
| [文件资源管理器和访达](skills/dsphere-desktop/references/capabilities.md#foreground-object-operations) | “列出当前文件夹中可见的 CSV 文件。如果列表不完整，请告诉我。” |

## 常见问题

| 遇到的情况 | 处理方法 |
| --- | --- |
| 列表里找不到助手 | 用当前系统用户打开一次客户端，再点击 **重新检测**。仍未出现时，查看[外部客户端配置指南](skills/dsphere-desktop/references/client-setup.zh-CN.md)。 |
| 安装后仍显示 **离线** | 保持浏览器运行，检查登录和订阅状态，再点击 **刷新**。如果看到 **激活**，请在没有桌面任务运行时切换到目标副本。 |
| 显示 **就绪**，但助手找不到桌面工具 | 按提示重启客户端或新建会话。检查客户端中的 `dsphere-desktop` 配置，再重复第 3 步的只读检查。 |
| Mac 无法截屏或输入 | 按 [macOS 权限说明](skills/dsphere-desktop/references/setup-macos.zh-CN.md)检查系统提示中对应进程的权限。 |
| Windows 注册失败 | 用平时登录电脑的用户按 [Windows 安装说明](skills/dsphere-desktop/references/setup-windows.zh-CN.md)检查，并保留之前能用的安装副本。 |

更新前先结束正在运行的桌面会话。重新打开 **安装电脑操作**，选择提示有更新的客户端，完成后再次核对两处连接状态。要查看卸载步骤，请展开 **连接、更新和卸载**。

## 安装包与文档

Windows 和 macOS 共用 `skills/dsphere-desktop/`。两个平台的程序分别位于 `assets/native/windows-x64/` 和 `assets/native/macos-arm64/`。安装或更新时，扩展只下载当前平台对应的程序。

Windows 和 Mac 可独立发布。请按操作系统读取对应的版本文件，并根据[安装与更新指南](installation-guide.md)校验其中指定的固定 Git 标签，再从该标签安装。`latest-version.json` 仅供旧版安装程序兼容使用。

| 资源 | 说明 |
| --- | --- |
| [Windows x64](latest-windows-x64.json) · [Apple 芯片 Mac](latest-macos-arm64.json) | 各平台的版本号及发布标签 |
| [发布记录](RELEASE.md) | 各平台的安装包、校验值和发布检查 |
| [Skill](skills/dsphere-desktop/SKILL.md) · [桌面任务指南](skills/dsphere-desktop/references/desktop-automation.zh-CN.md) | 助手如何观察、操作并核对结果 |
| [数据与授权说明（英文）](skills/dsphere-desktop/references/data-and-consent.md) | 助手能看到什么，以及信息可能发送到哪里 |
| [GitHub](https://github.com/dsphere/dsphere-desktop) · [Gitee](https://gitee.com/dsphere/dsphere-desktop) | 两个官方发布镜像 |

## 许可证

[MIT 许可证](LICENSE)保留了 Cua 的原始版权声明。第三方组件遵循各自的许可证。
