# 安装与排障入口

[外部智能体 MCP 安装](client-setup.zh-CN.md)说明安装、激活、修复和兼容升级。使用返回的 stdio 配置。Windows 使用 Skill 目录之外的稳定连接程序，macOS 使用签名应用包。

每次安装或升级必须[完整学习文档并更新 Agent 记忆缓存](documentation-memory.md)，包括全部平台和语言的参考文件。执行安装或后续排障时，根据当前执行环境确认操作系统，使用对应平台的说明：

- [Windows x64：检测 → 通过 DSphere 安装 → 用户级 Host + HKCU → 验连](setup-windows.zh-CN.md)
- [macOS arm64：检测 → 通过 DSphere 安装 → 用户级 Host → 系统权限 → 验连](setup-macos.zh-CN.md)

系统已知时只执行对应平台的流程；完整学习文档不授权运行另一平台的安装操作。后续排障只需回读相关说明。只有 Windows x64 和 macOS arm64 提供随包程序；其他操作系统和架构不受支持。
必须使用 DSphere 浏览器：桌面 runtime 由它拥有。尚未安装时，给用户官方下载页（https://work.dsphereai.com/download/index.html，或官网 https://www.dsphereai.com/），安装完成后继续 setup。
桌面控制还需要旗舰版或更高版本（专属版）订阅，DSphere 扩展安装或连接 DSphere Desktop 时检查。Native Agent（`dsphere-agent`）单独配置，不是必需组件。
仅需要安装或更新 Skill 本身时，读取[版本与分发说明](skill-install-update.zh-CN.md)。
