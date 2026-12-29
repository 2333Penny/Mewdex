# Mewdex · 喵答 🐾

**Sometimes your AI wants to send a meme, too.**  
**其实，AI 也有想发表情包的时候。**

<p align="center">
  <img src="examples/intro-en.png" width="49%" alt="The user asks for a quiet example. The cat replies, “I’ll be quiet.”">
  <img src="examples/intro-zh.png" width="49%" alt="用户说「还是不行」，戴眼镜的猫回复「这次有线索了」。">
</p>

*Illustrative chats with real stickers. · 本页对话为示意，表情包由喵答实际制作。*

Mewdex is a skill that lets your existing AI agent reply with cat memes. Keep your model and chat as usual. Your agent still writes code, does research, and solves problems. Sometimes a cat says what your agent is really thinking.

喵答是一款让你的 Agent 学会发猫猫表情包的 Skill。不用换模型，也不用改变聊天习惯。它照常写代码、做研究、帮你解决问题，偶尔用一张猫猫表情包，说出心里的潜台词。

We hope those little surprises brighten your workday.  
希望这些不经意出现的小猫，能给你的工作日带来一点治愈。

[Install · 安装指南](#install)　·　[Image credits · 图片来源](#credits)

## 🐱 When does the cat show up? · 喵答什么时候会出现？

In everyday chats, Mewdex doesn’t add a sticker to every reply. The cat chimes in when there’s a joke to play along with and stays out of the way when you’re working.

日常聊天里，喵答不会每条都配图。有梗可接时，猫猫才来凑个热闹。你专心工作时，它就安静待着，不打扰你。

![A budget question gets a plain answer. A secret party plan gets a wink. · 预算问题只回文字，聊到保密的惊喜派对时，猫猫提醒「低调点」。](examples/chat-surprise.png)

![The final draft is approved just in time to leave work. · 终于过稿，猫猫先装淡定，再准点下班。](examples/chat-approved.png)

Install Mewdex in a chat and your agent will be asked to include a sticker with every reply there, even if you change topics. In other chats, expect a cat when discussing Mewdex or cat memes, calling your agent “kitty,” or requesting a sticker. Text-only requests and strict formats take priority.

在哪条聊天里装好喵答，猫猫就在哪条聊天里常驻，从安装确认开始，每轮都配一张，换话题也一样。其他聊天里，讨论喵答（含追问）、聊猫咪表情包、叫它「猫猫」或直接要图时也会要求配图。你要求纯文字或指定严格格式时，猫猫会跳过这一轮。

## 🌏 Memes that speak your language · 你说什么语言，猫猫就说什么语言

Mewdex captions each meme in the language you’re chatting in.

你用什么语言聊天，喵答就用什么语言给猫图配字。

![Three chats in Chinese, English and Japanese · 中英日聊天动图示例](examples/mewdex-trio.gif)

### 🪶 Lightweight and unobtrusive · 很轻，不打扰

Mewdex uses a local image library and adds the caption on your device. It doesn’t need a separate image generation model or load all 94 images into each chat turn. Token overhead varies by client and by whether a sticker is sent.

喵答在本地选图、加字，无需额外的生图模型，也不用每轮都把 94 张图交给 Agent。额外的 Token 消耗取决于客户端和当轮是否配图。

### 🎛️ You're in control · 随时听你的

![Pause automatic stickers, ask for one cat, resume and set a chat preference. · 暂停自动配图、单独索图、恢复及本会话每轮配图。](examples/chat-controls.png)

“Pause automatic stickers” and “Resume automatic stickers” apply to the same version across apps on this device. You can still ask for a cat while paused. “Add a cat to every reply in this chat” applies only here.

「关闭自动配图」和「开启自动配图」会影响本机同版本的喵答。暂停时仍可说「来张猫图」。想让猫猫常驻，可以说「只在这个会话里，每次正常回复都配一张猫图」。

### 🔒 Privacy · 关于隐私

Mewdex doesn’t publish your stickers. Your chat client handles messages and attachments.

喵答不会主动公开分享你的表情包。聊天和附件由你使用的客户端处理。

<a id="install"></a>

## ⚡ Installation · 安装指南

### 1. Install with one message · 一句话安装

Send either message to your agent.  
任选一句，复制给你的 Agent。

```text
Install Mewdex for yourself using INSTALL.md at https://github.com/2333Penny/Mewdex and send me a cat sticker to test it.
```

```text
请按 https://github.com/2333Penny/Mewdex 里的 INSTALL.md 给你自己安装喵答，装好后发张猫图给我看看。
```

Your agent needs to run commands on your computer. If it can’t open GitHub, [download the ZIP](https://github.com/2333Penny/Mewdex/archive/refs/heads/main.zip), extract it and share the folder with your agent. First-time setup downloads 22–28 MB of tools for adding captions. No hook approval is needed.

Agent 需要能在你的电脑上执行命令。如果它打不开 GitHub，请[下载 ZIP](https://github.com/2333Penny/Mewdex/archive/refs/heads/main.zip)，解压后让它打开项目文件夹。首次安装会下载约 22～28 MB 的制图工具，无需点击信任 Hook。

[Instructions for agents · 给 Agent 的安装说明](INSTALL.md)

### 2. Install from a terminal · 终端安装

If your agent has already installed Mewdex, skip to section 3. Otherwise, [download the ZIP](https://github.com/2333Penny/Mewdex/archive/refs/heads/main.zip), extract it and open a terminal in the folder containing `miaoda-ambient`.

如果 Agent 已经装好，直接看第 3 节。手动安装时，[下载 ZIP](https://github.com/2333Penny/Mewdex/archive/refs/heads/main.zip) 并解压，在能看到 `miaoda-ambient` 文件夹的目录打开终端。

**macOS**

```sh
sh ./miaoda-ambient/setup.sh install
```

**Windows · PowerShell**

```powershell
.\miaoda-ambient\setup.ps1 install
```

Setup selects the only agent it detects. If it finds several or none, append the ID below, for example `install claude`.

只检测到一个 Agent 时会自动选中。检测到多个或没有检测到时，在命令末尾加上下面的代号，例如把 `install` 改为 `install claude`。

### 3. Using Mewdex in each agent · 不同 Agent 怎么用

| Agent | ID · 代号 | Get started · 首次使用 |
|---|---|---|
| Codex | `codex` | Open a new chat · 新开聊天即可使用 |
| Claude Code | `claude` | Start a new session · 新开会话即可使用 |
| Qwen Work · 千问办公国内版 | `qwen` | Enable Mewdex in Skills · 在技能页启用喵答 |
| Doubao Work · 豆包工作 | `doubao` | Import [Mewdex-Doubao.zip](Mewdex-Doubao.zip) · 上传技能，选择「本地电脑」 |
| WorkBuddy | `workbuddy` | Import [Mewdex-Skill.zip](Mewdex-Skill.zip) · 在技能页上传含图库的技能包 |

Try “Send me a Mewdex cat sticker.”  
试着说「喵答，发张猫图给我看看」。

[Full setup and removal guide · 完整安装与卸载指南](miaoda-ambient/README.md)

A standalone terminal install has no installation chat. Without a stable chat ID, the rule lasts only while the agent remembers the installation. We tested Codex and Doubao Work on macOS. Your agent decides when to use Mewdex, so a new chat may start with text alone. Windows and other clients still need end-to-end testing.

独立终端安装不绑定聊天。客户端没有稳定会话标识时，常驻依赖对话记忆。我们在 macOS 上实测了 Codex 和豆包工作。是否调用喵答由 Agent 判断，新会话第一条可能只回文字。Windows 和其他客户端仍待完整实测。

<a id="credits"></a>

## 🖼️ Image credits & usage · 图片来源与使用说明

Thanks to everyone who captured, created, and collected these cat memes.  
感谢所有拍下、创作和整理这些猫猫表情包的人。

The MIT license applies only to original code. The 94 images and derived examples are for demonstration and personal learning only. Rights belong to their respective owners. Source credits do not establish permission to redistribute the images.

MIT 许可仅适用于原创代码。94 张图片及其衍生示例仅供演示和个人学习使用，图片权利归各自权利人。标注来源不代表已取得公开分发许可。

For a credit correction or removal, [open an issue](https://github.com/2333Penny/Mewdex/issues/new) with the image ID or filename and a link to the original. Please keep personal information private.

如有侵权或署名问题，请通过 [GitHub Issues](https://github.com/2333Penny/Mewdex/issues/new) 联系我们更正或删除，附上图片编号或文件名及原作链接。请勿公开个人隐私信息。

- [Image credits & removal · 图片来源与删除说明](miaoda-ambient/ASSETS.md)
- [Sources for all 94 images · 全部 94 张图片来源表](miaoda-ambient/SOURCES.csv)
- [MIT License · 代码许可](LICENSE)

---

**If your AI ever sends a meme that makes you laugh out loud, we’d love to see it.**  
**如果哪天，你的 AI 突然发了一张让你笑出声的表情包，欢迎分享给我们。**

Give this kitty a star if it made your day. ⭐  
喜欢的话，给这只小猫一颗 Star 吧。⭐
