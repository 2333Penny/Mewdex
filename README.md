# Mewdex · 喵答 🐾

**Sometimes your AI wants to send a meme, too.**  
**其实，AI 也有想发表情包的时候。**

When your agent says “Of course,” it might already be exhausted.

当你的 Agent 回复你「好的」的时候，其实它已经很累了。

| English | 中文 |
|:---:|:---:|
| <img src="examples/H003-en.webp" width="212" alt="I'm fine."> | <img src="examples/H003-zh.webp" width="212" alt="我还能撑"> |

Mewdex teaches your agent to send cat memes. Keep your model and chat as usual. Your agent still writes code, does research, and solves problems. Sometimes a cat says what your agent is really thinking.

喵答让你的 Agent 学会发表情包。不用换模型，也不用改变聊天习惯。它照常写代码、做研究、帮你解决问题，偶尔用一张猫猫表情包，说出心里的潜台词。

We hope those little surprises brighten your workday.  
希望这些不经意出现的小猫，能给你的工作日带来一点治愈。

[Install · 安装指南](#install)　·　[Image credits · 图片来源](#credits)

## 🐱 When does the cat show up? · 喵答什么时候会出现？

In everyday chats, Mewdex doesn’t add a sticker to every reply. The cat chimes in when there’s a joke to play along with and stays out of the way when you’re working.

日常聊天里，喵答不会每条都配图。有梗可接时，猫猫才来凑个热闹。你专心工作时，它就安静待着，不打扰你。

| English | 中文 |
|:---|:---|
| **You**　What changed in the budget?<br>**Agent**　Travel went up by ¥2,000. Everything else stayed the same.<br><em>No sticker this time.</em> | **你**　这版预算改了哪几项？<br>**Agent**　差旅费增加了 2,000 元，其他项目没变。<br><em>这轮猫猫没出场。</em> |
| **You**　What did we name the surprise party plan?<br>**Agent**　We went with `proposal.pdf`.<br><img src="examples/M015-en.png" width="164" alt="Our little secret"> | **你**　惊喜派对的策划案存成什么名字了？<br>**Agent**　用了个很低调的名字，`proposal.pdf`。<br><img src="examples/M015-zh.png" width="164" alt="低调点"> |
| **You**　I get to leave on time today!<br>**Agent**　See you tomorrow!<br><img src="examples/E055-en.gif" width="164" alt="I'm out!"> | **你**　今天终于能准点下班了！<br>**Agent**　走，明天见！<br><img src="examples/E055-zh.gif" width="164" alt="撤！"> |
| **You**　Approved. No more edits.<br>**Agent**　Great, I’ve archived it.<br><img src="examples/H027-en.gif" width="164" alt="Totally calm"> | **你**　这版过了，不用再改了。<br>**Agent**　好的，已归档。<br><img src="examples/H027-zh.gif" width="164" alt="内心毫无波澜"> |

These are sample conversations with stickers made on request. Your agent decides when a sticker fits the conversation. Asking for text only or a strict format takes priority.

以上是示例对话，表情包由喵答按需制作。Agent 会根据上下文判断这一轮是否适合配图。你要求纯文字或指定严格格式时，猫猫会跳过这一轮。

## 🌏 Memes that speak your language · 你说什么语言，猫猫就说什么语言

Mewdex captions each meme in the language you’re chatting in. The same sleepy cat asks for “5 more minutes” in English, “再睡五分钟” in Chinese, and “あと5分” in Japanese.

你用什么语言聊天，喵答就用什么语言给猫图配字。同一只不想起床的猫，用英语说“5 more minutes”，用中文说「再睡五分钟」，用日语说「あと5分」。

![Sample chats in English, Chinese and Japanese · 中英日示例对话](examples/mewdex-trio.gif)

*Illustrative chats with real, manually requested stickers. · 模拟对话，配图为手动触发的真实成品。*

| English | 中文 | 日本語 |
|:---:|:---:|:---:|
| <img src="examples/E076-en.png" width="144" alt="Sure, I believe you"> | <img src="examples/E076-zh.png" width="144" alt="我信"> | <img src="examples/E076-ja.png" width="144" alt="信じるよ"> |
| <img src="examples/H027-demo-en.gif" width="144" alt="Act normal"> | <img src="examples/H027-demo-zh.gif" width="144" alt="装作很淡定"> | <img src="examples/H027-ja.gif" width="144" alt="平常心"> |
| <img src="examples/H050-en.png" width="144" alt="5 more minutes"> | <img src="examples/H050-zh.png" width="144" alt="再睡五分钟"> | <img src="examples/ja.png" width="144" alt="あと5分"> |

### 🪶 Lightweight and unobtrusive · 很轻，不打扰

Mewdex uses a local image library and adds the caption on your device. It doesn’t need a separate image generation model or load all 94 images into each chat turn. Token overhead varies by client and by whether a sticker is sent.

喵答在本地选图、加字，无需额外的生图模型，也不用每轮都把 94 张图交给 Agent。额外的 Token 消耗取决于客户端和当轮是否配图。

### 🎛️ You're in control · 随时听你的

| Language · 语言 | One sticker · 来一张 | Pause · 暂停 | Resume · 恢复 | Every reply in this chat · 本会话每轮配图 |
|---|---|---|---|---|
| English | Send a cat meme. | Pause automatic stickers. | Resume automatic stickers. | In this chat only, add a Mewdex cat meme to every regular reply. |
| 中文 | 来张猫图。 | 关闭自动配图。 | 开启自动配图。 | 只在这个会话里，每次正常回复都配一张喵答猫猫表情包。 |

Pause and resume apply across local installs of the same version. The last column is a request to your agent for this chat. It won’t change the default for other chats. You can still ask for a single sticker while automatic stickers are paused.

暂停和恢复会影响本机同版本的喵答。最后一列可以直接发给 Agent，作为当前会话的约定。这个约定只对当前会话生效，不影响其他聊天。暂停自动配图后，也能单独要一张。

### 🔒 Privacy · 关于隐私

Mewdex doesn’t publish your stickers. Your chat client handles messages and attachments.

喵答不会主动公开分享你的表情包。聊天和附件由你使用的客户端处理。

<a id="install"></a>

## ⚡ Installation · 安装指南

**Send this to your desktop agent · 复制这句话，发给你的 Agent**

> Install Mewdex for this agent using INSTALL.md at https://github.com/2333Penny/Mewdex and send me a cat sticker to test it.

> 请按 https://github.com/2333Penny/Mewdex 里的 INSTALL.md 给你自己安装喵答，装好后发张猫图给我看看。

Your agent needs to run commands on your computer. If it can’t open GitHub, [download the ZIP](https://github.com/2333Penny/Mewdex/archive/refs/heads/main.zip), extract it and share the folder with your agent. First-time setup downloads 22–28 MB of tools for adding captions. No hook approval is needed.

Agent 需要能在你的电脑上执行命令。如果它打不开 GitHub，请[下载 ZIP](https://github.com/2333Penny/Mewdex/archive/refs/heads/main.zip)，解压后让它打开项目文件夹。首次安装会下载约 22～28 MB 的制图工具，无需点击信任 Hook。

[Instructions for agents · 给 Agent 的安装说明](INSTALL.md)

### Doubao Work · 豆包工作

1. Let Doubao set up the cat pictures and captioning tools on your computer. If it can’t run commands, use the terminal instructions below with `doubao`.  
   先把上面那句话发给豆包工作。它会把猫图和加字工具放到你的电脑上。如果它不能执行命令，按下方终端说明指定 `doubao`。
2. Open **插件 · 技能 → 添加 → 上传技能** and select [Mewdex-Doubao.zip](Mewdex-Doubao.zip) from the extracted folder. Only this small instruction file is uploaded.  
   打开 **插件 · 技能 → 添加 → 上传技能**，选择解压目录里的 **Mewdex-Doubao.zip**，不用再解压。这个小包只告诉豆包怎么调用本机工具，不含图库。
3. After the security check, open **管理 → 技能 → 个人** and check that **Miaoda Ambient** is on. In a new chat, select **本地电脑** and ask “Send me a Mewdex cat sticker.”  
   安全检测完成后，在 **管理 → 技能 → 个人** 中确认 **Miaoda Ambient** 已开启。新开聊天，选择 **本地电脑**，说「喵答，发张猫图」。

If you see a gray placeholder, ask “Resend the original as an image attachment using its full local path.” To update only the skill instructions, choose **… → 替换** next to Miaoda Ambient and select the new ZIP.

如果只看到灰色占位，试着说「请用本地绝对路径把刚才的原图作为图片附件再发一次」。如果只更新技能说明，点 Miaoda Ambient 旁的 **… → 替换**，选择新版 Mewdex-Doubao.zip 即可。

### Terminal installation · 终端安装

Open a terminal in the folder containing `miaoda-ambient`. If exactly one agent is detected, setup selects it automatically.

在能看到 `miaoda-ambient` 文件夹的目录打开终端。如果只检测到一个 Agent，安装程序会自动选中它。

**macOS**

```sh
sh ./miaoda-ambient/setup.sh install
```

**Windows · PowerShell**

```powershell
.\miaoda-ambient\setup.ps1 install
```

To select a client, append its ID. For Doubao Work, end the command with `install doubao`. Use an ID if setup detects multiple agents or none.

要指定客户端，在命令末尾加上对应代号。例如豆包工作用 `install doubao`。检测到多个或没有检测到客户端时，也用这种方式。

| Agent | ID · 代号 | Next step · 下一步 |
|---|---|---|
| Codex | `codex` | Try a new chat · 新开聊天索要猫图 |
| Claude Code | `claude` | Try a new chat · 新开聊天索要猫图 |
| Qwen Work · 千问办公国内版 | `qwen` | Enable the skill · 在客户端启用技能 |
| Doubao Work · 豆包工作 | `doubao` | Import Mewdex-Doubao.zip · 按上方步骤导入小包 |
| WorkBuddy | `workbuddy` | Import [Mewdex-Skill.zip](Mewdex-Skill.zip) · 在技能页导入含图库的技能包 |

[Full setup and removal guide · 完整安装与卸载指南](miaoda-ambient/README.md)

We tested Codex and Doubao Work on macOS. Your agent decides when to use Mewdex, so a new chat may start with text alone. Windows and other clients still need end-to-end testing.

我们在 macOS 上实测了 Codex 和豆包工作。是否调用喵答由 Agent 判断，新会话第一条可能只回文字。Windows 和其他客户端仍待完整实测。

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
