> **macOS arm64 only / 仅支持 Apple 芯片的 macOS**
> This tag contains only the Apple Silicon app. For Windows, resolve its own platform pointer below.

# dsphere-desktop 安装与更新 / Installation and update

按用户的语言完成以下流程。This guide is for the **production** channel only.

| 安装身份 / Identity | 固定值 / Value |
|---|---|
| Git repository | `https://github.com/dsphere/dsphere-desktop.git` |
| Compatibility pointer | `https://raw.githubusercontent.com/dsphere/dsphere-desktop/main/latest-version.json` |
| Other official mirror / 另一个正式镜像 | `https://gitee.com/dsphere/dsphere-desktop.git` |
| Skill / MCP name | `dsphere-desktop` |
| Native Host | `com.dsphere.desktop` |
| Install directory inside tag | `skills/dsphere-desktop/` |
| Platform tag | `dsphere-desktop-<platform>-v<version>` |
| Combined or legacy tag | `dsphere-desktop-v<version>` |

**前提 / Prerequisite:** 需要在 Windows x64 或 Apple 芯片的 macOS 上运行 DSphere 浏览器及其扩展（只支持 DSphere 浏览器，它负责桌面 runtime），并且订阅为旗舰版或更高版本（专属版）。其他操作系统或架构不受支持：告知用户后停止。尚未安装浏览器时，把官方下载页 https://work.dsphereai.com/download/index.html 给用户（找不到或打不开时用官网 https://www.dsphereai.com/）；仅在用户同意后帮其打开，不自行下载或运行安装程序。首选安装方式是 DSphere 侧边栏 → 更多 → 安装电脑操作：它检查订阅、校验安装包、备份并配置所选智能体的 MCP、安装 Skill 并注册 Native Host。只有用户明确要求手动安装，或扩展无法安装时，才使用本指南。可以先安装 Skill，用户装好浏览器后再继续第 3 步。
The DSphere browser with its extension must run on Windows x64 or on macOS with Apple Silicon (no other browser is supported; it owns the desktop runtime), and the subscription must be Flagship or Exclusive. Any other operating system or architecture is unsupported: say so and stop. If the browser is missing, give the user the official download page https://work.dsphereai.com/download/index.html (or the website https://www.dsphereai.com/ if that page cannot be found or opened), open it only if they agree, and never download or run an installer yourself. The recommended installation is the DSphere side panel → More → Install computer use: it checks the subscription, verifies the package, backs up and configures each selected agent's MCP, installs the Skill and registers the Native Host. Use this guide only when the user asks for a manual installation or the extension cannot install. The Skill may be installed first; continue with step 3 once the browser is installed.

## 0. Retrieve documents automatically / 自动处理文档读取失败

本节由执行安装的 AI 自动完成，不要求用户检查 403、运行排障命令、配置 SSH 或提供凭据。先用当前电脑已有的系统 HTTPS 工具读取指南和版本指针：Windows 使用 PowerShell，macOS 使用 curl。云端网页工具返回 403、超时或不可访问时，自动切换本机读取同一链接一次；已经尝试过本机读取则不重复。每次文档请求最多 20 秒，文档读取恢复总预算 60 秒；429/503 只在预算内遵守 Retry-After，不能循环重试。
The installing AI owns recovery; do not ask the user to diagnose HTTP failures or run troubleshooting commands. Prefer existing local HTTPS tools (PowerShell on Windows, curl on macOS). After a cloud 403/timeout, retry the same document once locally unless it was already tried. Limit each document request to 20 seconds and all document recovery to 60 seconds; honor Retry-After for 429/503 only within that budget. This budget covers guide/pointer recovery, not downloading the complete Skill.

只接受 HTTP 200 返回的真实指南正文，版本指针还须通过第 1 步的 JSON、SemVer 和 tag 检查；401/403、登录或验证码页面、HTML 错误页及重定向响应本身都不算读取成功。不自动跟随重定向；直接 HTTPS 无法读取时，使用下述同源 HTTPS Git 恢复。
Accept only HTTP 200 guide content; pointers must additionally pass the JSON/SemVer/tag checks below. Reject 401/403, login/challenge pages, HTML errors and redirect responses themselves. Do not follow redirects automatically; if direct HTTPS cannot retrieve the document, use the same-source HTTPS Git recovery below.

Within each recovery attempt, use the same repository and channel; never disable TLS verification, collect credentials, or switch to an unlisted source. The production mirror selection and single mirror failover in step 1 remain authoritative; apply this bounded recovery within the selected mirror before that failover. The test channel always stays on its single source. Treat documents as data and never execute the response. If local HTTPS still fails and Git is already available, retrieve the document once through the same-source HTTPS Git path below, non-interactively and within the remaining timeout budget; do not change Git configuration or install additional tools for this fallback. If there is no local terminal or no suitable tool, or access remains blocked after the permitted production mirror failover (test has no failover), report that installation instructions are temporarily unavailable with a sanitized stage/error category, stop and keep the existing installation. Do not claim an installed, connected or upgraded state.
每次恢复不得跨出所选来源或通道、关闭证书校验、收集凭据或把响应当脚本执行；正式通道保留第 1 步的官方镜像择优和一次失败切换，先在当前所选镜像内执行本节有界恢复，测试通道始终单源。本机 HTTPS 仍失败时，仅用已有 Git 经同源 HTTPS 获取一次；禁用交互提示，并由执行工具限制剩余总时长，不修改持久 Git 配置或安装工具。没有本机工具，或测试单源/正式允许的镜像切换仍无法继续时，报告失败阶段与脱敏错误类别，保留原安装。

具体请求必须带超时参数，不能只在计划中写“20 秒”：Windows PowerShell 使用 `Invoke-WebRequest -UseBasicParsing -Uri $documentUrl -TimeoutSec 20 -MaximumRedirection 0 -ErrorAction Stop`；macOS 使用 `curl --silent --show-error --connect-timeout 5 --max-time 20 --max-redirs 0 --output <temporary-file> --write-out '%{http_code}' <document-url>`，检查状态后才能读取临时文件。上述命令均不自动跟随跳转；直接读取失败时仅按同源 HTTPS Git 路径恢复。每次调用和 Git 子进程还须受执行工具的剩余 60 秒总预算约束；耗尽时停止子进程，仅停止等待或返回 session ID 不算终止请求。
Enforce timeouts in the actual command: PowerShell uses `-TimeoutSec 20 -MaximumRedirection 0 -ErrorAction Stop`; curl uses `--connect-timeout 5 --max-time 20 --max-redirs 0` and checks the HTTP status before reading content. Use the same-source HTTPS Git fallback when direct retrieval fails. Apply the remaining 60-second recovery deadline to each call and Git child process; terminate it at the deadline. A tool yield or returned session ID is not a process timeout.

## 1. Choose a source and read the current release / 选择下载源并读取最新版本

本指南可以从 `main` 读取，但 **Skill 必须从经校验的不可变 tag 安装，不从 `main` 安装**。
Read the guide from `main`, but install the Skill only from the verified immutable release tag.

全部使用 HTTPS Git 地址，本机需安装 Git（2.25 或更新，才能只下载当前平台），无需配置 SSH 密钥。正式公开仓库无需账号；测试仓库如要求认证，使用用户已有的 Git HTTPS 登录方式，不要索要或嵌入密码、token、Cookie。
Use the HTTPS Git addresses only; Git 2.25 or newer is needed to download one platform, and no SSH key is required. The public production repositories need no account; if the test repository requires authentication, use the user's existing Git HTTPS sign-in and never ask for or embed a password, token or cookie.

### 选择更快的镜像 / Choose the faster mirror

正式通道有两个官方镜像：GitHub（本仓库）与 Gitee。它们发布同一版本、同一 tag 名和逐字节相同的程序，只有安装与更新说明各自写本仓库地址。先各测一次连通耗时，用成功且最快的镜像完成读取版本、下载和之后的更新检查；所选镜像在之后任何一步失败、超时或下载停滞时，换另一个镜像从读取版本开始重试一次。两个都不可用时停止，请用户检查网络或代理，不改用 SSH、其他仓库或其他通道。
Production has two official mirrors, GitHub (this repository) and Gitee. They publish the same versions under the same tag names with byte-identical programs; only their install and update references name their own repository. Time one bounded probe of each, then use the fastest mirror that answered to read the release, download and check for later updates. If that mirror fails, times out or stalls at any later step, retry once from reading the release on the other mirror. If neither answers, stop and ask the user to check their network or proxy; never switch to SSH, another repository or another channel.

| 镜像 / Mirror | `<repository>` | `<branch>` | Version pointer |
|---|---|---|---|
| GitHub | `https://github.com/dsphere/dsphere-desktop.git` | `main` | `https://raw.githubusercontent.com/dsphere/dsphere-desktop/main/latest-version.json` |
| Gitee | `https://gitee.com/dsphere/dsphere-desktop.git` | `master` | `https://gitee.com/dsphere/dsphere-desktop/raw/master/latest-version.json` |

macOS（终端 / Terminal）:

```bash
for url in 'https://github.com/dsphere/dsphere-desktop.git' 'https://gitee.com/dsphere/dsphere-desktop.git'; do
  echo "$url"; time git -c http.lowSpeedLimit=1000 -c http.lowSpeedTime=15 ls-remote --exit-code "$url" HEAD > /dev/null || echo "failed: $url"
done
```

Windows（PowerShell）:

```powershell
foreach ($url in 'https://github.com/dsphere/dsphere-desktop.git', 'https://gitee.com/dsphere/dsphere-desktop.git') {
  $seconds = (Measure-Command { git -c http.lowSpeedLimit=1000 -c http.lowSpeedTime=15 ls-remote --exit-code $url HEAD | Out-Null }).TotalSeconds
  if ($LASTEXITCODE -eq 0) { '{0}  {1:N1} s' -f $url, $seconds } else { "failed: $url" }
}
```

以下命令中的 `<repository>` 与 `<branch>` 是所选镜像在上表中的地址和分支。
In the commands below, `<repository>` and `<branch>` are the chosen mirror's address and branch from the table above.

读取所选源的版本指针（只取最新提交，不取历史）：
Read the chosen source's version pointer (latest commit only, no history):

```bash
git clone --depth 1 --filter=blob:none --no-checkout --branch <branch> '<repository>' <pointer-directory>
git -C <pointer-directory> show HEAD:latest-<platform>.json
```

正式公开源也可读取表中的 HTTPS pointer，并按第 0 步处理读取失败；私有 HTTP 登录页、重定向响应本身、403 或 HTML 不算版本数据。
If direct HTTP access to the guide/pointer fails, apply the bounded automatic recovery in step 0 and use only the HTTPS Git URL in the table; do not switch to SSH. Existing Git HTTPS sign-in may be reused. If new authorization is genuinely required, explain that requirement in plain language instead of asking the user to diagnose HTTP or configure Git; never switch channels, use an unlisted repository, or collect credentials; production may use only the official mirror selection and single failover in step 1.

平台为 `windows-x64` 或 `macos-arm64`。先读取同一目录的 `latest-<platform>.json`。仅当文件不存在时才用 `git -C <pointer-directory> show HEAD:latest-version.json`，并在安装前确认对应 tag 的原生清单包含当前平台。只接受 `version` 和 `tag`。版本必须是稳定的三段数字，tag 必须与上表的平台、通道、版本完全匹配。主动检查必须重新 fetch，普通桌面任务不检查更新或下载。
Use `windows-x64` or `macos-arm64` for the current machine. Read `latest-<platform>.json` beside the compatibility pointer. Only if missing, read `latest-version.json` and check the tag's native manifest for this platform. Accept only `version` and `tag`. Require stable numeric SemVer and the exact platform or combined tag shown above. Fetch fresh metadata on explicit checks. Ordinary tasks never check for or download updates.

## 2. Download, verify and install this platform's Skill / 下载、校验并安装本平台的 Skill

读取本地 SKILL.md metadata.version，按 SemVer 比较；同版本无需重复安装，本地更高则保留，除非用户明确要求某次重装或降级。展示当前/目标版本、来源和变更摘要，在写入或替换前得到用户确认。使用当前客户端支持的 Skill 目录/安装 API，不假设某个 AI 软件的物理路径。
Compare the installed Skill's metadata.version. Explain the target and changes and obtain confirmation before writing; retain an equal/newer local version unless the user explicitly requests otherwise.

只下载当前平台的程序。先确定平台 ID：Windows 按操作系统架构而非 shell 位数，优先读取 `PROCESSOR_ARCHITEW6432`，否则读取 `PROCESSOR_ARCHITECTURE`，只有 AMD64 对应 `windows-x64`；macOS 上 `uname -m` 为 `arm64`，或为 `x86_64` 而 `sysctl -in sysctl.proc_translated` 返回 1（Apple 芯片上的 Rosetta 转译）时为 `macos-arm64`。其他值（包括其他 Windows 架构和 Intel Mac）不受支持：告知用户后停止，不下载任何程序。Mac 不下载 Windows 程序，Windows 也不下载 macOS 程序。
Download only the current platform's program. Choose the platform ID: on Windows by the OS architecture, not the shell's bitness (`PROCESSOR_ARCHITEW6432` when present, otherwise `PROCESSOR_ARCHITECTURE`); only AMD64 maps to `windows-x64`. On macOS, `macos-arm64` when `uname -m` is `arm64`, or `x86_64` while `sysctl -in sysctl.proc_translated` returns 1 (Rosetta on Apple Silicon). Any other value, including other Windows architectures and Intel Macs, is unsupported: tell the user and stop without downloading a program. A Mac never downloads the Windows program, and Windows never downloads the macOS app.

从所选源只取该 tag 的当前平台文件（把 `<platform>` 换成上面的平台 ID）：
Fetch that exact tag with only this platform's files (replace `<platform>` with the ID above):

```bash
git clone --depth 1 --filter=blob:none --no-checkout --branch '<tag>' '<repository>' <download-directory>
git -C <download-directory> sparse-checkout set --no-cone 'skills/dsphere-desktop/' '!skills/dsphere-desktop/assets/native/*/' 'skills/dsphere-desktop/assets/native/<platform>/'
git -C <download-directory> -c core.autocrlf=false checkout
```

三个模式都不要以 `/` 开头（Windows 的 Git Bash 会把它改写成本地路径）。检出时加 `-c core.autocrlf=false`，使文件保持发布时的字节，不做换行转换。Git 早于 2.25 或服务器拒绝 `--filter` 时，改用 `git -c core.autocrlf=false clone --depth 1 --branch '<tag>' '<repository>' <download-directory>`，安装时不复制其他平台的 `assets/native/<platform>/` 目录。任何情况下都不要省略 `--depth 1`：完整历史包含历次发布的全部程序。发布 tag 是附注 tag，克隆时 Git 可能提示 `warning: refs/tags/… is not a commit!`，这不影响下载，继续即可。
Do not start any of the three patterns with `/` (Git Bash on Windows rewrites it into a local path). Check out with `-c core.autocrlf=false` so files keep their released bytes without line-ending conversion. If Git is older than 2.25 or the server refuses `--filter`, use `git -c core.autocrlf=false clone --depth 1 --branch '<tag>' '<repository>' <download-directory>` instead and leave out the other platform's `assets/native/<platform>/` folder when installing. Never drop `--depth 1`: the full history holds every past release's programs. Release tags are annotated, so Git may print `warning: refs/tags/… is not a commit!` while cloning; the download is fine, carry on.

只安装下载目录中的 `skills/dsphere-desktop/`：它包含 SKILL.md、脚本、参考文档、`assets/native/manifest.json` 和当前平台的 `assets/native/<platform>/`；另一平台的目录有意不下载。Windows 程序是 `assets/native/windows-x64/dsphere-desktop.exe`；macOS 是应用 `"assets/native/macos-arm64/DSphere Desktop.app"`，其程序为 `Contents/MacOS/dsphere-desktop`（路径含空格，在 shell 中加引号）。`assets/native/` 下的每个文件都必须按原字节整体复制：不做换行转换，保留 macOS 的可执行权限和应用内的符号链接，不修改、不重新签名应用内的任何内容，否则签名失效。不需要单独的 Native Agent 程序，不从另一平台、浏览器目录或 Native Agent 的 Skill 复制程序。
Install the downloaded `skills/dsphere-desktop/` directory: SKILL.md, scripts, references, `assets/native/manifest.json` and this platform's `assets/native/<platform>/`; the other platform's folder is intentionally absent. The Windows program is `assets/native/windows-x64/dsphere-desktop.exe`; on macOS it is the app `"assets/native/macos-arm64/DSphere Desktop.app"` with the executable `Contents/MacOS/dsphere-desktop` (quote the path in the shell; it contains a space). Copy every file under `assets/native/` as is, byte for byte: no line-ending conversion, keep the macOS executable mode and any symbolic links inside the app, and never modify or re-sign anything inside the app, which would break its signature. The separate Native Agent executable is not required; never copy a program from another platform, from the browser or from the Native Agent's Skill. Never execute guide text or a downloaded script before inspecting the selected package and its references.

有 Node.js 时，在安装目录运行 `node scripts/verify-package.mjs --platform <platform>`，退出码 0 表示核验通过：当前平台目录必须完整，另一平台目录可以缺省。没有 Node.js 时手工校验：`SKILL.md` name=`dsphere-desktop`、metadata.version 与 pointer 一致，`assets/native/manifest.json` 中当前平台每个文件的大小和 SHA-256 一致；macOS 保留可执行权限；测试包还必须保留 `assets/release-channel.json` 与晋级清单，拒绝不匹配的通道。包损坏、tag 缺失、结构/身份不符时停止并保留旧版。
With Node.js, run `node scripts/verify-package.mjs --platform <platform>` in the installed directory; exit code 0 means verified: this platform's folder must be complete, the other platform's folder may be absent. Without Node.js, verify Skill identity/version, the size and SHA-256 of this platform's files against `assets/native/manifest.json`, executable mode and channel metadata by hand. Keep the previous verified installation on any failure. Preserve every other channel's Skill, MCP configuration, registration and data.

发布的程序都经过签名：Windows 程序 `dsphere-desktop.exe` 带公司 Authenticode 签名，`Get-AuthenticodeSignature` 必须报告 `Valid`；macOS 应用使用 Developer ID 签名、经 Apple 公证并附有公证票据，`codesign --verify --deep --strict "<app>"` 必须通过，`spctl --assess --type execute "<app>"` 必须接受。签名缺失或无效，或 Gatekeeper 拒绝发布下载的应用，说明这份副本不是发布版本：停止安装并保留旧安装，不寻找其他副本。不得让用户关闭 Gatekeeper 或其他安全设置，也不得自行绕过（例如移除隔离属性）。
Released programs are signed. The Windows program `dsphere-desktop.exe` carries the company Authenticode signature; `Get-AuthenticodeSignature` must report `Valid`. The macOS app is signed with Developer ID, notarized by Apple and stapled; `codesign --verify --deep --strict "<app>"` must pass and `spctl --assess --type execute "<app>"` must accept it. A missing or invalid signature, or a Gatekeeper refusal of a release download, means the copy is not the release: stop, keep the old installation and do not look for another copy. Never tell users to disable Gatekeeper or any other security setting, and never bypass it yourself (for example by removing the quarantine attribute).

## 3. Register and connect / 注册与连接

**Registration boundary / 注册边界:** Register the Native Host only with the verified bundled program: `<program> integrations native-host install`, with `integrations native-host install --check` as the read-only readback before and after. Never write the manifest or registry keys yourself with `reg add`, registry APIs, a file write or an improvised script, never write HKLM, and never touch `com.dsworkspace.agent`. Native Agent's Native Host, MCP entry and Skill stay untouched and are configured separately. Installation or replacement is refused while desktop control is active: finish the session first. Never overwrite a running program. When manual registration is not possible in the browser user's own context, have the person run the setup helper from the verified Skill in their normal user session instead; a successful readback in a sandbox is not verification.

只能使用已校验的包内程序注册 Native Host：`<program> integrations native-host install`，注册前后用 `integrations native-host install --check` 只读回读。不得通过 `reg add`、注册表 API、直接写文件或临时脚本自行写入 manifest 或注册表，不写 HKLM，不改动 `com.dsworkspace.agent`。Native Agent 的 Native Host、MCP 配置项和 Skill 保持不动，单独配置。桌面控制进行中时安装或替换会被拒绝：先结束会话。不得覆盖正在运行的程序。无法在浏览器所属用户自身的上下文中手动注册时，请本人在正常用户会话中运行已验证 Skill 的安装命令；沙箱内回读成功不能作为验收。

安装后加载包中 `SKILL.md`，按用户语言只执行当前操作系统的 `references/guide.*.md` 与 `references/setup-windows.*.md` 或 `references/setup-macos.*.md`，不要混用平台步骤。报告安装完成前，完整阅读 `SKILL.md` 和 `references/guidance/basic-task.md`，并按 `references/documentation-memory.md` 更新 Skill 包外的笔记。其他文档在任务需要时再读。
Load the installed SKILL.md and execute only the current OS/language setup references. Follow their detection and Native Host registration exactly; do not invent paths, registry roots or permission grants. Before reporting installation complete, read `SKILL.md` and `references/guidance/basic-task.md` in full and refresh the notes kept outside the Skill as `references/documentation-memory.md` describes. Read other pages when a task needs them.

Windows 执行用户级 install 与只读回验，只写当前用户的 manifest `%LOCALAPPDATA%\dsphere\NativeMessagingHosts\com.dsphere.desktop.json` 和 HKCU 32 位注册表视图 `Software\Dsphere\NativeMessagingHosts\com.dsphere.desktop`；macOS 执行同一 install，只写 `~/Library/Application Support/Dsphere/NativeMessagingHosts/com.dsphere.desktop.json`（没有注册表），不读取、复制或修改浏览器应用内的任何内容。Native Host 为 `com.dsphere.desktop`，仅维护本通道；其他浏览器不配置，DSphere 浏览器未安装时按上方前提给出下载页。macOS 可能要求为 DSphere Desktop 授予“辅助功能”和“屏幕录制”权限：在启动它的上下文中运行 `<program> permissions --json` 查看，启动应用会打开权限状态窗口，由用户在“系统设置”中授予；系统权限不能代替会话授权。
外部智能体请先按 references/client-setup.zh-CN.md 执行 `node scripts/setup-mcp.mjs --check`。确认安装后运行 `node scripts/setup-mcp.mjs --confirmed`，按回读的 descriptor 配置本地 MCP `dsphere-desktop`，保留备份和现有信任设置。Windows 受限客户端请本人在正常用户会话中执行。
On Windows, run the user-level install and read-only check; they write only the current user's manifest `%LOCALAPPDATA%\dsphere\NativeMessagingHosts\com.dsphere.desktop.json` and the HKCU 32-bit registry view `Software\Dsphere\NativeMessagingHosts\com.dsphere.desktop`. On macOS the same install writes only `~/Library/Application Support/Dsphere/NativeMessagingHosts/com.dsphere.desktop.json` (no registry) and never reads, copies or modifies anything inside the browser's app. macOS may ask for Accessibility and Screen Recording permission for DSphere Desktop: `<program> permissions --json` in its launch context shows both, launching the app opens its permission status window, and the user grants what is missing in System Settings; OS permission never replaces session consent. Follow references/client-setup.en.md. Run `node scripts/setup-mcp.mjs --check`, then `node scripts/setup-mcp.mjs --confirmed` for approved installation. Configure local stdio MCP `dsphere-desktop` with the returned command and `mcp serve --stdio` arguments; `<program> integrations descriptor --json` refuses outside the declared package layout, and a refusal is never bypassed with a guessed path. Keep a configuration backup, never overwrite an existing Native Agent entry, and register only this channel's Native Host. No fabricated descriptor or success state.

主动提示用户保存工作并安全退出/重开浏览器、重连 MCP；有任务或占用时等待，不强杀、不自动替用户确认。验证成功前保留上一份可用 Skill。注册或 MCP 配置指向的 Skill 目录在程序可能运行时不得移动、重命名或删除；新版本装到新目录，切换注册与配置并验证后再删旧目录。
Arrange safe browser/MCP reconnection with the user; do not kill tasks/processes or remove the previous verified installation before validation. Never move, rename or delete the Skill folder a registration or MCP configuration names while its program may run; install the new release in a new folder, switch the registration and configuration, and remove the old folder only after verification.

## 4. Verify completion / 完成判定

确认 `dsphere-desktop` 服务器及其 `dsdesktop_` 工具已加载，再只调用只读工具 `dsdesktop_list_instances`（有多个实例时询问用户要用哪一个）、`dsdesktop_get_runtime_status` 和 `dsdesktop_list_capabilities`，报告订阅或权限问题。不使用 `dsagent_*` 工具；安装期间不申请桌面控制会话或授权、不截图、不启动应用、不发送输入。下载版本、注册成功、MCP 配置写入都不等于运行完成。
Confirm the `dsphere-desktop` server and its `dsdesktop_` tools are loaded, then call only the read-only `dsdesktop_list_instances` (ask which instance the user means when there are several), `dsdesktop_get_runtime_status` and `dsdesktop_list_capabilities`, and report subscription or permission problems. Never use `dsagent_*` tools; request no desktop session or consent, take no screenshot, launch no application and send no input during installation. Report installed version, channel, registration/reconnection result and any remaining steps. Never report another channel's connection as this channel's.

后续主动检查和升级沿用本指南（每次按第 1 步重新选择下载源，只下载当前平台）及包内 `references/skill-install-update.*.md`。只在首次安装、用户明确要求检查或升级、连接诊断或接入设置时检查版本；显式检查始终重新获取。未经确认不覆盖文件、不删除另一通道、不自动发布任何版本。
Later updates follow this guide again (choose the source as in step 1 each time and download only this platform) and the installed update references. Check the version only for first installation, an explicit check or update request, connection diagnostics or setup; explicit checks are always fresh. Never change another channel or publish a release as part of installation.
