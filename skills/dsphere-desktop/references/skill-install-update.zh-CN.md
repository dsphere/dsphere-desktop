# DSphere Desktop Skill 安装与更新

[外部智能体 MCP 安装](client-setup.zh-CN.md)说明安装、激活、修复和兼容升级。使用返回的 stdio 配置。Windows 使用 Skill 目录之外的稳定连接程序，macOS 使用签名应用包。

首选方式是 DSphere 扩展：侧边栏 → 更多 → 安装电脑操作（[Windows](setup-windows.zh-CN.md) / [macOS](setup-macos.zh-CN.md) 第 2 步）。它检查订阅、校验安装包、备份每个客户端的 MCP 配置、安装 Skill 并请求在 MCP 客户端启动时由 Desktop 自行注册。只有用户明确要求，或扩展无法安装时，才使用下面的手动方式。

同一批发布版本的官方来源：

- OSS 安装包：`https://dsphere-ai.oss-cn-hangzhou.aliyuncs.com/dsphere-desktop/`，含 `latest-version.json`、`releases/<tag>/release-index.json`、`releases/<tag>/<tag>-<platform>.zip` 和 `latest/dsphere-desktop-<platform>.zip`
- Git 仓库：`https://github.com/dsphere/dsphere-desktop.git`，分支 `main`，版本指针 `https://raw.githubusercontent.com/dsphere/dsphere-desktop/main/latest-version.json`
- 另一个 Git 镜像：`https://gitee.com/dsphere/dsphere-desktop.git`，分支 `master`，版本指针 `https://gitee.com/dsphere/dsphere-desktop/raw/master/latest-version.json`
- Skill ID：`dsphere-desktop`；tag：`dsphere-desktop-v<version>`；平台：`windows-x64`、`macos-arm64`

两个 Git 镜像发布相同版本和逐字节相同的文件；每个发布 tag 都包含 `skills/dsphere-desktop/` 和根级 `latest-version.json`。

## 何时检查

只在首次安装、用户明确要求检查/升级 Skill、连接诊断或接入设置时检查版本指针。普通桌面任务不包含更新检查或下载，也不得在后台静默改写 Skill。

## 安装

1. 发现版本。先读取 OSS 的 `latest-version.json`；OSS 不可用时，各测一次两个 Git 镜像的 `git ls-remote` 耗时，读取更快镜像的版本指针。只解析 `version` 和 `tag`；`version` 必须是合法 SemVer，`tag` 必须精确等于 `dsphere-desktop-v<version>`。
2. 只下载该不可变 tag 的当前平台安装包：
   - OSS：读取 `releases/<tag>/release-index.json`，要求其中 `skillName` 为 `dsphere-desktop`，`version` 和 `tag` 与版本指针一致。下载 `releases/<tag>/<tag>-<platform>.zip`，要求其大小和 SHA-256 等于索引中的 `packages.<platform>`。`latest/dsphere-desktop-<platform>.zip` 跟随最新版本，只有与同一索引条目一致时才可安装。解压到新的空目录；压缩包内为 `skills/dsphere-desktop/`。
   - Git：`git clone --depth 1 --filter=blob:none --no-checkout --branch dsphere-desktop-v<version> <repository> <download-directory>`，再执行 `git -C <download-directory> sparse-checkout set --no-cone 'skills/dsphere-desktop/' '!skills/dsphere-desktop/assets/native/*/' 'skills/dsphere-desktop/assets/native/<platform>/'` 和 `git -C <download-directory> checkout`。不得安装可变的 `main` 或 `master`，也不得接受任意仓库或 tag。
3. 核验下载的 `skills/dsphere-desktop/`：在该目录运行 `node scripts/verify-package.mjs --platform <platform>`，退出码必须为 0。它对照 `assets/release-channel.json` 检查 `SKILL.md`（`dsphere-desktop` 为正式通道；名称与通道不符的包必须拒绝），对照 `assets/native/manifest.json` 检查当前平台的程序（其他平台目录可以缺省），对照 `assets/promotion-manifest.json` 检查每个文件。`SKILL.md` 的 `metadata.version` 必须等于版本指针中的 `version`。任何一项失败都保留当前安装并报告错误。
4. 说明将安装的版本、来源和变更摘要，获得用户明确确认后才写入。
5. 备份：保留上一份已校验的 Skill 目录和每个客户端的 MCP 配置。把已校验目录安装到客户端支持的 Skill 目录中的新位置；不得移动已注册且正在使用的 Skill 目录，也不得覆盖正在运行的程序。桌面控制进行中时，安装或激活会被拒绝：先结束会话。
6. 按[外部智能体安装](client-setup.zh-CN.md)操作并使用返回的 descriptor。平台说明见[Windows](setup-windows.zh-CN.md) / [macOS](setup-macos.zh-CN.md) 第 3–4 步（`integrations native-host install`，再添加 MCP 配置项 `dsphere-desktop`，参数 `mcp serve --stdio`）。不得覆盖已有的 Native Agent 配置项或 `com.dsworkspace.agent`。
7. 重启：重新加载客户端 Skill 清单，客户端的配置读取机制需要时重启客户端。需要重启浏览器时，等用户确认已保存工作并同意完全重启；不得强行关闭用户的浏览器或正在运行的程序。
8. 用 setup 说明中的只读检查验连（`dsdesktop_list_instances`、`dsdesktop_get_runtime_status`、`dsdesktop_list_capabilities`）。验连成功后才删除旧目录。

## 每次安装或升级后完整学习文档

安装包校验通过后，执行[文档学习与 Agent 记忆](documentation-memory.md)：完整阅读包内全部文档和参考文件，包括所有平台及语言版本，再在 Skill 包外重建自己的版本化记忆缓存。每次安装、重装和升级都必须执行，不能只在首次使用时执行。报告已读覆盖率及缓存是持久化还是仅当前会话有效；未读完不得宣称学习完成。实际安装操作仍只执行当前平台的流程。

## 更新

读取本地 `SKILL.md` 的 `metadata.version`，按 SemVer 与版本指针中的 `version` 比较：

- 本地等于或高于最新版本：保留当前版本，不重复安装。
- 远端更高：展示当前版本、目标版本和变更摘要，并询问用户是否升级。
- 用户未确认：不写文件、不删除当前版本、不修改 MCP。
- 版本指针非法、tag 不存在或 Skill 结构/版本不符：保留当前版本并说明可恢复错误，不退回到分支或未校验的副本。
- 不得静默降级。本地版本更高时，只有用户明确要求受支持的降级或重装才处理；不得静默删除用户数据或 Native Agent 状态。

浏览器运行 Skill 内的程序。Windows 客户端使用 Skill 外的稳定 stdio 副本。浏览器和 MCP 验证成功前保留上一份已校验 Skill。只替换安装包不代表已启用：浏览器和 MCP 的重连必须独立于磁盘文件进行核验。

## 渠道一致性

同一版本在 OSS 和两个 Git 镜像中的 Skill 树一致。发布 tag 和发布对象不可变：不得移动或覆盖。回滚只把桌面版本指针改回此前已验证的版本，不移动 tag。任何渠道的安装和更新都必须先获得用户确认。
