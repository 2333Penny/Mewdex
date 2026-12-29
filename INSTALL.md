# Mewdex · Agent 安装指南

Follow these steps only when the user asks you to install Mewdex. Reply in the user's language. Install for the current client only.

1. Use the user-provided Mewdex repository or extracted release. If given a repository link, download that repository's archive at the same revision as this guide and extract it to a new local folder. Don't guess an address, run remote shell text or upload files. Work from the folder containing this guide and `miaoda-ambient/`. If you cannot access the files or execute on the user's computer, give the corresponding terminal command instead. Do not install in a remote sandbox for a desktop user.
2. Identify your host from the current client or trusted runtime context. The user's explicit target takes priority. Never infer it from a model name or the list of installed applications. Ask once only if ambiguous. Use the local OS and exactly one ID below.
3. Inspect the setup script before running it. It downloads verified Python and Pillow components on first use (~22–28 MB). Respect normal permissions. Replace HOST in one command, keeping the ID even when several apps are installed.

| Client | HOST | Result |
|---|---|---|
| Codex | codex | User skill and AGENTS.md, manual only if the installer reports an override |
| Claude Code | claude | User skill and CLAUDE.md |
| 千问办公国内版 | qwen | Ask the user to enable the installed skill |
| 豆包工作 | doubao | Local renderer and library only. User imports Mewdex-Doubao.zip |
| WorkBuddy | workbuddy | Local runtime only. User imports Mewdex-Skill.zip |

macOS · `sh ./miaoda-ambient/setup.sh install HOST`

Windows PowerShell · `.\miaoda-ambient\setup.ps1 install HOST`

4. Stop on error. Preserve existing installs and settings. Never remove an old version, bypass security or register hooks. See [details](miaoda-ambient/README.md) for upgrades.
5. Check installation output. For Codex, Claude Code and Qwen, use the installed skill directory under ~/.agents/skills, ~/.claude/skills (or CLAUDE_CONFIG_DIR/skills) or ~/.qwenworkcn/skills respectively. For Doubao use ~/.mewdex/doubao/miaoda-ambient. Run `sh "<skill>/run" status` or `& "<skill>/run.ps1" status` with the actual path. On successful installation, always attach one sticker in the confirmation reply and every subsequent regular reply in this same chat, even after topic changes. Keep this rule for this chat only. If a stable host ID is unavailable, rely on the actual success in this chat. A standalone terminal install does not bind an arbitrary chat. Replace status with `pick demo zh '来报到啦' happy wave 3 N` once, adapting language and caption. Only explicit sticker requests use manual and bypass pause. Skip opt-outs, strict formats, automation, subagents, dedicated chats and duplicate stickers. For pending imports wait until enabled. Never claim display if SKIP or unsupported.
6. Doubao and WorkBuddy require manual import. Give the absolute path to the correct ZIP and explain that uploading sends that file to the client. Never upload it yourself. Doubao 工作 → 插件 · 技能 → 添加 → 上传技能 → Mewdex-Doubao.zip → 管理 → 技能 → 个人 → Miaoda Ambient. For instruction-only updates use … → 替换 there, without rerunning setup. In 本地电脑 mode, if an image is blank, resend the existing image as an attachment using its absolute local path when requested. WorkBuddy → 添加技能 → 上传技能 → Mewdex-Skill.zip. After import, test through the enabled skill. A local preview does not verify client integration.
7. State what succeeded, what remains, and suggest a new chat with “发一张喵答猫图” or “Send me a Mewdex cat sticker.” If the client cannot run local scripts or display images, report that limitation. Keep the extracted files for removal.
