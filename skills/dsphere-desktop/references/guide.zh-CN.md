# 安装与排障入口

[外部智能体 MCP 安装](client-setup.zh-CN.md)说明安装、激活、修复和兼容升级。使用返回的 stdio 配置。Windows 使用 Skill 目录之外的稳定连接程序，macOS 使用签名应用包。

每次安装或升级后，阅读 [Skill](../SKILL.md) 和[基础任务指引](guidance/basic-task.md)，并[更新 Agent 笔记](documentation-memory.md)。其他文档在任务需要时再读。执行安装或后续排障时，根据当前执行环境确认操作系统，使用对应平台的说明：

- [Windows x64：检测 → 通过 DSphere 安装 → 用户级 Host + HKCU → 验连](setup-windows.zh-CN.md)
- [macOS arm64：检测 → 通过 DSphere 安装 → 用户级 Host → 系统权限 → 验连](setup-macos.zh-CN.md)

系统已知时只阅读并执行对应平台的流程。只有 Windows x64 和 macOS arm64 提供随包程序；其他操作系统和架构不受支持。
必须使用 DSphere 浏览器：桌面 runtime 由它拥有。尚未安装时，给用户官方下载页（https://work.dsphereai.com/download/index.html，或官网 https://www.dsphereai.com/），安装完成后继续 setup。
桌面控制还需要旗舰版或更高版本（专属版）订阅，DSphere 扩展安装或连接 DSphere Desktop 时检查。Native Agent（`dsphere-agent`）单独配置，不是必需组件。
仅需要安装或更新 Skill 本身时，读取[版本与分发说明](skill-install-update.zh-CN.md)。
