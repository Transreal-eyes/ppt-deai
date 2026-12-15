# 下载与安装

三种装法，按你的情况选一种即可。全部离线可用，不需要 API Key。

- [方式一：git clone（推荐，能更新）](#方式一git-clone推荐能更新)
- [方式二：下载 ZIP（不用装 git）](#方式二下载-zip不用装-git)
- [方式三：只用体检脚本（单文件）](#方式三只用体检脚本单文件)
- [装到哪个目录：各 Agent 的 skills 路径](#装到哪个目录各-agent-的-skills-路径)
- [验证安装](#验证安装)
- [更新与卸载](#更新与卸载)
- [常见问题](#常见问题)

---

## 方式一：git clone（推荐，能更新）

```bash
# Windows PowerShell / macOS / Linux 通用
git clone https://github.com/Transreal-eyes/ppt-deai.git
```

国内网络慢时用镜像前缀：

```bash
git clone https://ghproxy.net/https://github.com/Transreal-eyes/ppt-deai.git
# 或
git clone https://gh-proxy.com/https://github.com/Transreal-eyes/ppt-deai.git
```

克隆下来就是完整的一层目录 `ppt-deai/`，里面直接是 `SKILL.md`、`references/`、`scripts/`。

> 如果你之前配置过 `url.https://ghproxy.net/https://github.com/.insteadOf`，clone 会自动走镜像；但后续 `git pull` 也可能被改写，必要时 `git -c url.https://github.com/.insteadof= pull`。

---

## 方式二：下载 ZIP（不用装 git）

1. 打开 <https://github.com/Transreal-eyes/ppt-deai>
2. 右上角绿色 **Code** 按钮 → **Download ZIP**
3. 解压，得到 `ppt-deai-main/` 文件夹
4. **把它重命名为 `ppt-deai`**（Agent 靠文件夹名和 `SKILL.md` 识别，名字保持一致最省事）
5. 移动到下面的 skills 目录

国内下载慢时用镜像直链：

```
https://ghproxy.net/https://github.com/Transreal-eyes/ppt-deai/archive/refs/heads/main.zip
```

Windows 一键（PowerShell，改一下目标路径即可）：

```powershell
$dest = "$env:USERPROFILE\.claude\skills"
New-Item -ItemType Directory -Force -Path $dest | Out-Null
Invoke-WebRequest "https://ghproxy.net/https://github.com/Transreal-eyes/ppt-deai/archive/refs/heads/main.zip" -OutFile "$env:TEMP\ppt-deai.zip"
Expand-Archive "$env:TEMP\ppt-deai.zip" -DestinationPath $dest -Force
Rename-Item "$dest\ppt-deai-main" "ppt-deai" -ErrorAction SilentlyContinue
```

---

## 方式三：只用体检脚本（单文件）

如果你暂时不想装 skill，只想扫一下手上的 PPT：

```bash
# 直接下载脚本
curl -L -o audit.py https://raw.githubusercontent.com/Transreal-eyes/ppt-deai/main/scripts/audit.py
python audit.py 你的文件.pptx
```

`audit.py` 只用 Python 标准库，不需要 `pip install` 任何东西。也可以把它拷到任何项目里当独立工具用。

---

## 装到哪个目录：各 Agent 的 skills 路径

Skill 的本质就是一个含 `SKILL.md` 的文件夹。把 `ppt-deai/` 放进对应位置即可。

| Agent / 环境 | 个人级目录 | 项目级目录 |
|---|---|---|
| **Claude Code** | `~/.claude/skills/ppt-deai/` | `<项目>/.claude/skills/ppt-deai/` |
| **Codex** | `~/.codex/skills/ppt-deai/` | `<项目>/.codex/skills/ppt-deai/` |
| **Cursor** | — | `<项目>/.cursor/skills/ppt-deai/`（或用 Rules 引用 `SKILL.md`） |
| **豆包 / 通用 Agent Skills** | `~/.agents/skills/ppt-deai/` | `<项目>/.agents/skills/ppt-deai/` |

Windows 下的实际路径：

```powershell
# Claude Code（个人级）
$env:USERPROFILE\.claude\skills\ppt-deai

# Codex（个人级）
$env:USERPROFILE\.codex\skills\ppt-deai

# 通用
$env:USERPROFILE\.agents\skills\ppt-deai
```

macOS / Linux：

```bash
mkdir -p ~/.claude/skills && cp -R ppt-deai ~/.claude/skills/
# 或
mkdir -p ~/.codex/skills && cp -R ppt-deai ~/.codex/skills/
```

装完后目录结构应该是：

```
~/.claude/skills/ppt-deai/
├── SKILL.md
├── references/
├── scripts/
└── templates/
```

**注意**：不要只拷 `SKILL.md` 一个文件。规则手册在 `references/`、脚本在 `scripts/`，缺了会退化成只有一个提示词的 skill。

---

## 验证安装

```bash
# 1. 文件在不在
ls ~/.claude/skills/ppt-deai/SKILL.md

# 2. 脚本能不能跑
python ~/.claude/skills/ppt-deai/scripts/audit.py --help

# 3. 拿一个真文件试
python ~/.claude/skills/ppt-deai/scripts/audit.py 任意汇报.pptx
```

能打印出 `PPT 去 AI 味体检报告` 就成功了。

装载到 Agent 后，在对话里输入 `ppt-deai` 或"给这份 PPT 去 AI 味"，Agent 应能读到 `SKILL.md` 的 description 并加载。

---

## 更新与卸载

```bash
# 更新（git 方式装的）
cd ~/.claude/skills/ppt-deai && git pull --ff-only

# 卸载
rm -rf ~/.claude/skills/ppt-deai          # macOS / Linux
Remove-Item -Recurse -Force ~\.claude\skills\ppt-deai   # Windows PowerShell
```

---

## 常见问题

**Q：Windows 上 `python` 和 `python3` 用哪个？**
用 `python`。如果报 `9009` 或提示找不到命令，说明 Python 没进 PATH，重装时勾选 "Add Python to PATH"。

**Q：需要装 `python-pptx` 吗？**
不需要。`audit.py` 直接解 `pptx` 的 zip 结构读 `slideN.xml`，只用标准库。只有你要**写出** PPTX 时才需要 `python-pptx`（那是另一回事）。

**Q：为什么字号统计比我看到的少？**
从母版 / 版式继承来的字号不会写在每页的 `slideN.xml` 里，脚本只能统计页内显式声明的字号。报告里已注明这一点，遇到偏低时以肉眼核对为准。

**Q：Agent 装了两个 skill 会不会打架？**
不会。skill 靠 `name` 和 `description` 路由。如果同时装了别的 PPT skill，建议在提示里点名："用 ppt-deai 检查这份 PPT"。

**Q：报告说"风险分 38"，是不是很差？**
分数只是启发式参考（越高越安全），不等于"AI 生成概率"。它用来排序该先改哪几处，不是判决书。

**Q：能商用吗？**
原创部分 MIT；但借鉴自 lieflat 的文案规则是 CC BY-NC 4.0，**非商业**。商用前请读 [NOTICE.md](../NOTICE.md) 并联系原作者授权。