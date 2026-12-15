# 为外部智能体配置 DSphere Desktop

仅在用户要求安装、修复或升级时操作。先确认发行来源、签名、版本和渠道。保留 Skill 目录名，使用 dsphere-desktop 或 dsphere-desktop，保留 dsphere-agent 的全部设置。

## 核验本机安装

在已安装的 Skill 目录中运行 `node scripts/setup-mcp.mjs --check`。该命令只读校验发行文件、本机注册和 stdio 程序。用户确认安装后，缺少注册或程序时运行 `node scripts/setup-mcp.mjs --confirmed`。它调用包内安装程序并回读注册。完成后再执行一次只读检查。失败时保留原副本。

Windows 打包、受限或不同用户的客户端不能代写注册表。请本人在浏览器所属用户的正常桌面会话中进入已验证目录，执行上述确认命令并返回 descriptor。遇到 REGISTRATION_NOT_VERIFIED 先查明原因。仅在用户明确选择切换副本、控制已结束后，在目标目录运行 `node scripts/setup-mcp.mjs --switch`。清单冲突或核验失败时停止。

Windows 将兼容的 stdio 副本放在 Skill 同级的 .dsphere-desktop-connect 目录，浏览器运行已选 Skill。macOS 继续使用签名的应用包。禁止猜测路径、改为 HTTP 或覆盖正在使用的程序。

## 客户端配置与验证

严格使用 descriptor 中的 name、command 绝对路径和 args 数组。Codex 先执行 `codex mcp get <descriptor.name>`。缺失时用实际值执行 `codex mcp add <descriptor.name> -- "<descriptor.command>" mcp serve --stdio`。Claude Code、Cursor、OpenCode 等使用自己的本地 stdio 配置或 CLI。无需环境变量。先备份，保留匹配配置、其他服务、信任选项和自定义设置。只迁移唯一可确认的本渠道旧配置。有歧义、被禁用或固定时停止。回读配置，仅在客户端要求时重新加载。

在 DSphere 中点「重试」，或注册后按系统指南操作「完成连接」。在目标智能体中调用 dsdesktop_list_instances、dsdesktop_get_runtime_status 和 dsdesktop_list_capabilities，确认实例和版本。无法核实时报告待验证。安装过程不申请控制、不截图、不发送输入。

空闲时从面板更新。Windows 保留正在运行的程序，按需使用 SHA-256 目录存放新连接器。按已验证的 descriptor 核对命令，路径变更时重载客户端。连接器过旧或与注册的 Skill 不在同一根目录时，自动启动可能不可用，网关也可能缺少 Office 方法。请同时核对网关方法和运行时目录。浏览器和 MCP 均验证通过后再处理旧副本，不重放任务。
