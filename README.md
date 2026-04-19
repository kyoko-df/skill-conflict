# Skill Conflict Checker (AI Skill)

[English](#english) | [中文](#中文) | [日本語](#日本語)

---

<a name="english"></a>
## 🇺🇸 English

This project is a lightweight **AI Skill** designed for coding assistants like Claude Code and Codex.

It acts natively *as a skill*. It leverages the AI agent's *own* reasoning and context window to detect skill conflicts locally, without needing external dependencies, node modules, or API Keys!

### Features
- 🔍 **Python Scanner**: A zero-dependency Python script (`scan.py`) that grabs skill metadata from whichever directories you choose. It supports repeated `--dir` arguments and still falls back to `~/.claude/skills` and `~/.codex/skills` when no directories are passed.
- 🧠 **Native AI Analysis**: The `SKILL.md` instructs your AI assistant to first ask which directories to scan, then ask whether to allow cross-agent comparison, and finally use its own reasoning to analyze overlapping functionalities. No API keys required!
- 📊 **Beautiful Reports**: The AI assistant natively formats the report back to you in Markdown.

### Prerequisites

- Python 3 (comes pre-installed on macOS and most Linux distros)

### How to use

Since this project itself is an AI Skill, you just need to tell your AI assistant (Claude Code, etc.) to use it!

Just ask your AI:
> "帮我检查一下我安装的技能有没有冲突" (Please check if my installed skills have any conflicts)

The AI will automatically trigger the `skill-conflict-checker` skill, ask which directories to scan, ask whether to compare skills across directories, run `python3 scan.py` with the selected `--dir` arguments, analyze the JSON natively, and reply with the results!

Manual scanner example:

```bash
python3 scan.py --dir ~/.claude/skills --dir ~/.codex/skills
```

---

<a name="中文"></a>
## 🇨🇳 中文

本项目是一个专为 Claude Code 和 Codex 等 AI 编程助手设计的轻量级 **AI 技能 (Skill)**。

它以**原生 Skill** 的方式运行。不需要安装繁重的 Node.js 依赖，也不需要你提供额外的 OpenAI API Key。它直接利用 AI 助手**自身**的推理能力和上下文窗口，在本地帮你找出发生冲突的技能！

### 特性
- 🔍 **Python 扫描器**：一个零第三方依赖的极简 Python 脚本 (`scan.py`)，可以按你指定的目录提取技能元数据，支持重复传入 `--dir` 参数；如果你不传参数，仍会默认回退到 `~/.claude/skills` 和 `~/.codex/skills`。
- 🧠 **原生 AI 分析**：`SKILL.md` 会先引导 AI 助手询问要扫描哪些目录，再询问是否允许跨 agent 对比，随后读取 JSON 结果并用它自己聪明的大脑去分析哪些功能重叠了。完全不需要配置 API Key！
- 📊 **美观的报告**：AI 助手会自动在聊天窗口中用 Markdown 给你输出排版精美的冲突分析报告。

### 前置要求

- Python 3 (macOS 和大多数 Linux 发行版都自带了)

### 如何使用

因为这个项目本身就是一个 AI Skill，所以你只需要告诉你的 AI 助手（比如 Claude Code）去使用它就可以了！

配置好后，直接对 AI 说：
> "帮我检查一下我安装的技能有没有冲突"

AI 就会自动触发 `skill-conflict-checker` 技能，先问你要扫描哪些目录，再问你是否允许跨目录或跨 agent 对比，然后在后台按你选择运行 `python3 scan.py --dir ...` 拿到数据，自己进行深度思考分析，最后把报告发给你！

手动运行扫描器的示例：

```bash
python3 scan.py --dir ~/.claude/skills --dir ~/.codex/skills
```

---

<a name="日本語"></a>
## 🇯🇵 日本語

このプロジェクトは、Claude Code や Codex などの AI コーディングアシスタント向けに設計された軽量な **AI スキル (Skill)** です。

**ネイティブなスキル**として動作します。外部の依存関係や Node モジュール、追加の API キーは必要ありません。AI アシスタント**自身**の推論能力とコンテキストウィンドウを活用して、ローカルでスキルの競合を検出します！

### 特徴
- 🔍 **Python スキャナー**: 外部依存のないシンプルな Python スクリプト (`scan.py`) を使用し、指定したディレクトリからスキルのメタデータを取得します。`--dir` を複数回指定でき、未指定時は `~/.claude/skills` と `~/.codex/skills` を既定値として使います。
- 🧠 **ネイティブ AI 分析**: `SKILL.md` の指示により、AI アシスタントは最初にスキャン対象ディレクトリを確認し、その後にディレクトリ間比較を許可するか確認してから、JSON 出力を読み取り、自身の強力な LLM を使って機能の重複を分析します。API キーは一切不要です！
- 📊 **美しいレポート**: AI アシスタントがネイティブに Markdown で整形された競合レポートを出力します。

### 前提条件

- Python 3 (macOS およびほとんどの Linux ディストリビューションに標準搭載されています)

### 使い方

このプロジェクト自体が AI スキルなので、AI アシスタント (Claude Code など) に「これを使って」と伝えるだけです！

その後、AI に次のように頼むだけです：
> "インストールしたスキルに競合がないかチェックして"

AI は自動的に `skill-conflict-checker` スキルをトリガーし、最初にスキャン対象ディレクトリを確認し、その後にディレクトリ間の比較可否を確認してから、選択内容に応じて `python3 scan.py --dir ...` を実行し、ネイティブに分析して結果を返してくれます！

手動でスキャナーを実行する例:

```bash
python3 scan.py --dir ~/.claude/skills --dir ~/.codex/skills
```
