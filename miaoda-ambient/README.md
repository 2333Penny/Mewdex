# 喵答 · Mewdex

让 Agent 在合适的时候用一只猫接话。它根据上下文选择表情和台词，图片在本地制作。无需注册 Hook，也不用单独授予 Hook 信任。

Your agent can add a cat sticker when it fits the conversation. It writes the caption in your language and renders the sticker locally. No hook registration or hook approval is needed.

## 安装指南 · Installation

解压 ZIP，在能看到 `setup.sh` 和 `setup.ps1` 的 `miaoda-ambient` 文件夹中打开终端。按系统执行一行，下面只检测到一个支持的客户端时会自动选中。

Extract the ZIP and open a terminal inside `miaoda-ambient`, next to the setup scripts. Run one command for your platform. Setup automatically selects the client when it detects exactly one.

**macOS**

```sh
sh ./setup.sh install
```

**Windows · PowerShell**

```powershell
.\setup.ps1 install
```

以 Codex 为例，看到「安装完成」后，新开聊天说「猫猫，你在干嘛呢？」。如果只看到文字，先确认客户端允许执行本地命令并显示图片。安装程序不会替你关闭系统安全提示。

In Codex, start a new chat after installation and say “Send me a cat sticker.” If you only see text, check whether the client supports local commands and inline images. Keep normal system security prompts enabled.

首次安装从 GitHub 和 PyPI 下载约 22–28 MB 的 Python 和 Pillow，校验后放入用户目录，不修改系统 Python。用 `check` 替换 `install` 可以预检包和运行环境。保留解压目录方便卸载。

Setup downloads and verifies about 22–28 MB of Python and Pillow dependencies in your home folder. It leaves system Python alone. Replace `install` with `check` to run a preflight. Keep the extracted folder for removal.

## 其他客户端 · Other clients

如果检测到多个 Agent 或没有检测到，请在命令末尾加上对应代号再运行。例如，使用 Codex 就把末尾的 `install` 改为 `install codex`。每次安装到一个客户端。

If setup finds several agents or none, add the agent ID after `install` and run the command again. For example, use `install codex` for Codex. Install one client at a time.

| 客户端 · Client | 代号 · ID | 安装范围 · What changes |
|---|---|---|
| Codex | `codex` | 用户技能和 AGENTS.md · User skill and AGENTS.md |
| Claude Code | `claude` | 用户技能和 CLAUDE.md · User skill and CLAUDE.md |
| 千问办公国内版 | `qwen` | 写入 ~/.qwenworkcn/skills，手动确认启用 · Enable the skill in the client |
| 豆包工作 | `doubao` | 本机保存图库和制图工具，在插件 · 技能 → 添加 → 上传技能选择 Mewdex-Doubao.zip · Install locally, then import Mewdex-Doubao.zip |
| WorkBuddy | `workbuddy` | 准备运行环境，导入 Mewdex-Skill.zip · Import Mewdex-Skill.zip |

导入 ZIP 可能上传文件，请先确认客户端的处理方式。后三款需要宿主选中技能。Windows 和各客户端的自动触发、内联展示仍需实机验证。

Import may upload files. Review how your client processes them first. The last three clients may require selecting the skill manually. Windows and automatic display across clients still need device testing.

## 旧版与覆盖规则 · Upgrades and overrides

已安装同名技能或仍有旧喵答 Hook 时，安装器会停止。先备份，使用原版卸载命令，再安装新版。请勿直接删除整个配置文件。Codex 存在非空 AGENTS.override.md 时仅安装手动技能，保留两份指令文件。

If the skill or an old Mewdex hook is present, back up your setup and use the previous version’s uninstaller first. Keep your other configuration intact. A nonempty Codex AGENTS.override.md selects manual mode and leaves both instruction files unchanged.

## 开关与卸载 · Controls and removal

说「关闭自动配图」「开启自动配图」或「喵答状态」。暂停后仍可主动索图。也可将下方命令中的 `remove codex` 替换为 `off`、`on` 或 `status`。其他客户端替换代号。豆包工作还需执行下方命令并把 codex 换为 doubao，随后在客户端移除技能。WorkBuddy 在客户端内移除。

Ask to pause, resume or check stickers. Direct requests still work while paused. Replace `remove codex` below with `off`, `on` or `status`. Substitute the client ID for other installations. For Doubao, run remove doubao and remove the skill in the app. For WorkBuddy, remove the skill in the app.

```sh
sh ./run remove codex
```

```powershell
.\run.ps1 remove codex
```

卸载保留 ~/.mewdex 中的备份、运行环境和缓存。同版开关在本机共享。喵答脚本不上传聊天，客户端仍可能处理和计费相关文本、附件及工具调用。

Removal keeps backups, runtime and cache in ~/.mewdex. The switch is shared across local installs of this version. Mewdex scripts do not upload chats. Your client may process and bill for text, attachments and tool calls.

## 图片来源 · Image credits

94 张图片仅供演示和个人学习。正式使用前请替换为你有权使用的图片。如有侵权或署名问题，请通过 [GitHub Issues](https://github.com/2333Penny/Mewdex/issues/new) 联系维护者并提供图片编号与原作链接，以便核实、修正或删除。[逐图说明](ASSETS.md) · [来源表](SOURCES.csv) · [代码许可](LICENSE)

The 94 images are for demonstration and personal learning. Replace them with images you have permission to use before production. For corrections or removal, [open an issue](https://github.com/2333Penny/Mewdex/issues/new) with the image ID and original link. The MIT license covers original code only.
