# Windows 安装与排障

仅在 Windows x64 上使用本页。完整 Skill 提供唯一的程序 `assets/native/windows-x64/dsphere-desktop.exe`；其他 Windows 架构不受支持。首次使用、更新或离线恢复都按下列步骤顺序执行。只有已确认在线、且本次未更新的日常任务才跳过 setup。

## 执行顺序

已安装、已配置、已注册和已连接是不同的状态；文件复制成功不代表连接已在运行。工具存在或读取本文件都不代表配置已经完成。

- 已有 Skill 时先看[外部智能体 MCP 安装](client-setup.zh-CN.md)说明安装、激活、修复和兼容升级。使用返回的 stdio 配置。Windows 在 Skill 目录之外存放与当前版本匹配的连接程序，macOS 使用签名应用包。
- 更新或移动 Skill：先按[Skill 安装与更新](skill-install-update.zh-CN.md)处理，再对新位置执行第 3–5 步。
- 工具缺失、实例列表为空或没有 runtime：执行第 1 步，再执行第 5 步。安装面板中智能体列表为空时提供“重新扫描”和 setup 指引，不能改为只用浏览器执行任务。
- 任一步失败：报告实际错误和失败步骤。不要宣称配置完成，也不要把重启当作修复。

## 1. 检测

1. 按操作系统架构而非 shell 位数选择平台：存在 `PROCESSOR_ARCHITEW6432` 时读取它，否则读取 `PROCESSOR_ARCHITECTURE`。只有 `AMD64` 对应 `windows-x64`；其他值不受支持，报告后停止。
2. 必须已安装 DSphere 浏览器，并且浏览器及其扩展正在运行。尚未安装时，给用户官方下载页（`https://work.dsphereai.com/download/index.html`；找不到或打不开时用官网 `https://www.dsphereai.com/`）。主动提出帮用户在默认浏览器中打开该页面，仅在用户同意后打开。不要自行下载或运行安装程序，不使用其他地址，也不推荐其他浏览器。等用户告知安装完成后再继续。
3. `dsdesktop_` 工具已加载时，执行第 5 步的只读检查；能正常返回即表示 setup 已完成。
4. 已安装 Skill 时，`integrations native-host install --check`（第 3 步）只读回读注册，不写入。

## 2. 通过 DSphere 扩展安装

打开「更多 → 安装电脑操作」，只选择目标智能体。面板核验订阅和发行包，安装 Skill 并备份客户端配置。启动所选客户端让 Desktop 自行注册，再点「重试」。受限客户端按下面说明在普通用户会话中安装。Native Agent 保持独立。

桌面控制进行中时，安装或激活会被拒绝：先结束会话。安装后按面板提示重启或重新加载每个所选 MCP 客户端（退出后重新打开、开启新会话，或在其连接器管理中对该服务器点击“信任”），然后执行第 5 步。

源码分支生成的是未签名的开发包；正式签名和发布是单独的发布门禁。不要编造发布地址。

## 3. 手动注册 Native host

[外部智能体 MCP 安装](client-setup.zh-CN.md)说明安装、激活、修复和兼容升级。使用返回的 stdio 配置。Windows 在 Skill 目录之外存放与当前版本匹配的连接程序，macOS 使用签名应用包。

```powershell
node scripts\verify-package.mjs --platform windows-x64
```

`$DesktopExe` 是已校验的 `assets\native\windows-x64\dsphere-desktop.exe` 的绝对路径：

```powershell
& $DesktopExe integrations native-host install --check
& $DesktopExe integrations native-host install
& $DesktopExe integrations native-host install --check
```

第一次 `--check` 只读，尚未注册时会失败。成功时输出一行 JSON，含 `registered: true`、`host` 及其 `manifestPath`；失败时输出错误码并以非零退出。最后一次 `--check` 必须成功。

该命令只写当前用户的桌面 host：manifest `%LOCALAPPDATA%\dsphere\NativeMessagingHosts\com.dsphere.desktop.json`，以及 `HKCU\Software\Dsphere\NativeMessagingHosts\com.dsphere.desktop` 的 32 位注册表视图。不要自行写入这些位置，不要替换 `com.dsworkspace.agent`，也不要写 HKLM。手动注册的 host 通过安装面板的连接重试或重启浏览器来启动。

## 4. 手动配置 MCP 客户端

[外部智能体 MCP 安装](client-setup.zh-CN.md)说明安装、激活、修复和兼容升级。使用返回的 stdio 配置。Windows 在 Skill 目录之外存放与当前版本匹配的连接程序，macOS 使用签名应用包。

## 5. 重启并只读验连

客户端的配置读取机制需要时，重启所选外部智能体。需要重启浏览器时，等用户确认已保存工作并同意完全重启；不得为完成 setup 强行关闭浏览器。

随后只执行只读检查，在申请任何本机桌面授权之前完成：

1. 确认 `dsphere-desktop` 服务器及其 `dsdesktop_` 工具已加载。缺失时请用户重启智能体；不修改设置，也不重新安装。
2. 调用 `dsdesktop_list_instances`。有多个实例时，询问用户要使用哪一个。
3. 对该实例调用 `dsdesktop_get_runtime_status` 和 `dsdesktop_list_capabilities`，报告订阅或权限问题。

检查期间不申请控制会话、不截图、不启动应用、不发送输入。浏览器和 MCP 的重连必须独立于磁盘文件进行核验。

## 更新与移动

安装包只含一个程序；runtime、driver 和 overlay 进程并发使用同一文件。不要移动已注册且正在使用的 Skill 目录，也不要覆盖正在运行的程序。把新版本安装到新目录，注册并核验（第 3–5 步），新组合正常工作后才删除旧目录。普通桌面任务不包含更新检查或下载。获取发布版本请读取[Skill 安装与更新](skill-install-update.zh-CN.md)。

## 完成外部安装的连接

[外部智能体 MCP 安装](client-setup.zh-CN.md)说明安装、激活、修复和兼容升级。使用返回的 stdio 配置。Windows 在 Skill 目录之外存放与当前版本匹配的连接程序，macOS 使用签名应用包。先完成本机注册，浏览器只确认已注册的主机。

1. 运行 `integrations native-host prepare-connect`。请求仅保存在本机，24 小时后过期。重新生成会使旧回执失效。
2. 重新打开浏览器侧边栏，在「完成连接」中核对 Desktop 版本、渠道和目录。先结束正在进行的会话，再由本人点击「连接」。浏览器会校验软件包、账号和实际应答的运行程序。
3. 运行 `integrations native-host verify-connect` 核验回执。保留客户端安装命令返回的 descriptor，单独核验 MCP。

## 状态与卸载

「更多 → 安装电脑操作」显示本机状态快照。点击刷新可重新查询。导出状态报告仅包含版本、状态、范围和计数等信息，不包含任务内容。停止不要求有效订阅，同时会撤销长期授权。两个平台都在顶部控制栏显示「是」和「否」。选择「是」仅授权 15 分钟，不保存长期授权。危险动作仍需单独确认。

卸载前停止控制并关闭浏览器。用已校验的副本运行 `integrations native-host uninstall --check`，确认注册指向该副本。仅在确实要删除此注册时运行 `integrations native-host uninstall`，只移除匹配的用户级注册和清单。若 Windows 拒绝当前调用环境，请停止，不得手工修改注册表。备份每个客户端配置后，只移除指向该副本的 Desktop 服务条目。保留仍被其他客户端引用的共享 Skill。核实路径和归属后再移除不再使用的副本，保留导出文件、本地恢复记录以及未决操作。
