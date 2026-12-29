语言：[繁體中文](README.md) | [简体中文](README.zh-CN.md) | [English](README.en.md) | [日本語](README.ja.md)

> **公开边界**：本仓库是 BOYA 官方 Skills 的唯一公开来源。Desktop、Website、Web、API 与产品资产维持在私有的 [BOYA Product](https://github.com/DylanChiang-Dev/BOYA-product) monorepo；Skills 不需要 BOYA 帐号即可下载与安装。

<div align="center">

# 博雅 Boya

### 文理兼修的 AI 论文与实验工作流

**不会写代码，也可以用 BOYA Desktop / Codex / Claude Code / OpenCode，把一篇论文从「模糊题目」一步步推到「可以交出去」。**

<strong>AI 做苦工，你做判断。</strong><br/>
Boya 帮你磨题、查引用、读文献、设计方法与实验、判读结果、搭大纲、修初稿、自我审查、准备答辩与投稿对标；<br/>
但不替你编文献、不代写结论、不挑好看的结果、不帮你隐藏 AI 使用。

*A BOYA Desktop / Codex / Claude Code / OpenCode workflow for researchers in the humanities, social sciences and STEM — from vague idea to pre-registered experiment and submission-ready paper, no coding required.*

<br/>

[![Stars](https://img.shields.io/github/stars/DylanChiang-Dev/BOYA-skills?style=for-the-badge&logo=github&color=ffca28)](https://github.com/DylanChiang-Dev/BOYA-skills/stargazers)
[![Forks](https://img.shields.io/github/forks/DylanChiang-Dev/BOYA-skills?style=for-the-badge&logo=github&color=42a5f5)](https://github.com/DylanChiang-Dev/BOYA-skills/network/members)
[![License: MIT](https://img.shields.io/badge/License-MIT-4caf50?style=for-the-badge)](LICENSE)
[![Skills](https://img.shields.io/badge/skills-26-7e57c2?style=for-the-badge)](#二十六个-skill)
[![version](https://img.shields.io/badge/version-2.9.1-7e57c2?style=for-the-badge)](MEMORY.md)
[![繁体中文](https://img.shields.io/badge/繁體中文-First-e4002b?style=for-the-badge)](#)

</div>

---

如果你正在写论文，Boya 不是要把你变成工程师，而是把导师、研究方法课、投稿前检查清单里那些「没人一次讲清楚」的步骤，拆成 agent 可以陪你走的流程。

你可以从这里开始：

- **题目太大**：把一个模糊想法缩成可研究问题。
- **文献太乱**：查引用真伪，整理文献矩阵与综述线索。
- **要做实验**：先写死怎么判输赢并锁定预注册，再正式跑；跑完照事先的规则如实判读，没通过也照写。
- **初稿要交**：先自我审查、排引用格式、写 AI 使用揭露，再准备答辩或投稿。

本页是简体中文版，繁體中文主檔见 [README.md](README.md)；中国大陆高校使用注意见下方[专节](#-中国大陆高校使用注意)。English and Japanese introductions are available in [README.en.md](README.en.md) and [README.ja.md](README.ja.md). 2.6.0 起每个 skill 都能用英文叫用并以英文回复，见下方「[用英文叫用](#-用英文叫用)」与 [GUIDE.en.md](GUIDE.en.md)。

完整使用手册见 [GUIDE.md](GUIDE.md)：安装后从哪里开始、不同研究阶段该用哪个 skill、templates / knowledge / evals 怎么配合。

一句话讲清楚这个仓库在做什么：**把导师脑子里那种「看三篇文献就知道这题能不能做」的判断，尽量拆成明白的规则与提问，写成你随时叫得动的流程。** 它缩小信息差，但不替你做研究。

## 🧭 核心信念

> ### AI 是副驾驶，不是机长。

Boya 的最高设计原则是**人类在环（human-in-the-loop）**：流程可以自动接力，但每一个「只有你能决定」的关卡都会**硬停下来等你拍板**——这也是它和「全自动论文机」的唯一分界。底下四条，都是这个原则的展开。

- **苦工外包，判断自留。** skill 处理检索、查核、格式、模拟提问；研究问题、方法选择与诠释，永远是你的。
- **凡引用必回源。** `reference-check` 只证明文献存在与书目相符；承重主张要再用 `claim-audit` 定位原文核对，修不修仍由你决定。外部证据：一项 2026 年 Nature 论文的对照实验里，把文献检索模组换成直接呼叫一般模型（o4-mini）后，15 份实验提案的参考文献平均有 44.5% 是编造的（Ghareeb et al., [doi:10.1038/s41586-026-10652-y](https://doi.org/10.1038/s41586-026-10652-y)；作者自评，特定模型下的结果）。
- **透明而非遮掩。** 全部 skill 鼓励留痕与 AI 使用揭露，目标是质量，不是隐藏协作事实。
- **看研究类型分路，不贴文理标签。** `boya` 开始时判断你的结论靠什么撑（读材料诠释／访谈问卷／实验或计算），能看出来就不问；学科只决定期刊、结构与引用格式的惯例。
- **人类在环，不是一键跑完。** 这不是全自动论文机——流程会自己接力唤起下一步，但到「只有你能决定」的关卡就停；每一步 AI 干活、你握方向盘。

## 🗺️ 工作流地图

从一个念头到一篇可以投出去的论文，二十六个 skill 各守一段，`boya` 在最上层导航。研究设计那一关不按文科理科分，而是看结论靠什么撑：读材料诠释、访谈问卷走研究设计；做实验或跑程序比结果走实验设计与结果判读；两种都有就两条都走，最后在大纲汇合：

```mermaid
flowchart TD
    Start([💡 一个念头]) --> S1[磨题目<br/>research-question]
    S1 --> S2[找文献<br/>literature-search→reference-check]
    S2 --> S3[读文献<br/>literature-analysis]
    S3 --> SF[理论框架<br/>theoretical-framework]
    SF --> S4[研究设计<br/>research-design]
    S3 -.实验型研究.-> SE[实验设计与预注册<br/>experiment-design]
    SE --> SR[实验记录与结果判读<br/>experiment-analysis]
    S4 --> S5[搭骨架<br/>paper-outline]
    SR --> S5
    S5 --> S6[写初稿<br/>academic-revision]
    S6 --> S7[自我审查<br/>manuscript-review]
    S7 --> SC[承重主张回源<br/>claim-audit]
    SC --> S8[定稿・答辩<br/>thesis-defense-prep · citation-format · bilingual-abstract]
    S8 --> S9[投稿对标<br/>journal-fit]
    S9 --> S10[伦理揭露<br/>ai-use-disclosure]
    S10 -.收到审稿意见.-> SRR[审稿回复<br/>review-response]
    SR -.需要画图.-> SFG[科研图表<br/>research-figure]
    S10 --> End([📄 可投出去的论文])
    RM{{boya<br/>全程导航书脊}} -.随时定位你在哪.-> S1
    RM -.该唤哪个 skill.-> S5
    RM -.哪些只有你能决定.-> S10
    RR{{research-record<br/>选用项目文件}} -.启用后同步检查点.-> RM
```

## 📦 二十六个 skill

> **一个入口＋二十五个专用 skill＝二十六个**。用户只需先呼叫 `boya`，它会自动接力；熟练用户仍可直接呼叫任何专用 skill。1.0 的真实案例证据保留，2.0 新增主张查核、选用研究文件、批准后局部修订与逐题新手定位；每个 skill 实际跑过哪些材料，照实记在 [`VERIFICATION.md`](VERIFICATION.md)。

### 核心 · 一阶段一个

| skill | 功能 | 阶段 |
|---|---|---|
| [`research-question`](skills/research-question) | 苏格拉底式磨题：问题意识 → 有界发散 → 三问收敛（新／可行／谁在乎）→ 导师模拟 → 一页研究问题简报；只追问不给答案 | 磨题 |
| [`literature-search`](skills/literature-search) | 文献探勘：把研究问题拆成检索策略，用 OpenAlex / Crossref / Semantic Scholar 捞**待核候选清单**、按相关性分层；选用「先读哪篇」出处提示（回查 CSSCI／TSSCI／北大核心／AMI核心／SSCI／A&HCI 官方名单、标版次年份，查不到标待查），交棒查核与精读；绝不编造、查无标待人工 | 找文献 |
| [`reference-check`](skills/reference-check) | 参考文献查核：以公开 API 核对存在性与书目栏位，抓 DOI 贴错、拆名与已查来源未找到；查无不判虚构 | 找文献 |
| [`literature-analysis`](skills/literature-analysis) | 文献精读与矩阵：单篇四栏笔记（主张／证据／方法／可挑战处）、跨篇对照矩阵、综述对话地图 | 读文献 |
| [`theoretical-framework`](skills/theoretical-framework) | 理论框架定锚：从文献地图摊候选框架（解释什么／理论代价／库存支撑）、推荐分层（主框架→中介机制→实证抓手→落点）、硬 GATE 让你拍板主框架；另有辅助框架嵌入与逆向体检两模式。 | 框架 |
| [`research-design`](skills/research-design) | 研究设计：方法地图、起草访谈大纲／问卷＋人工校准、角色扮演预访谈、编码建议（诠释留你）、统计谬误核验 | 设计 |
| [`experiment-design`](skills/experiment-design) | 实验设计与预注册：把要证明的一句话摊成「结果偏哪边各说什么」、核对比的是不是同一件事、固定其他条件、配基线与上限、调与验分开、自动评分配人工对照、先试跑量费用再锁定 | 实验设计 |
| [`experiment-analysis`](skills/experiment-analysis) | 实验记录与结果判读：每次正式执行一张记录卡、锁定后的改动写偏离记录、照预注册判定假设、每句结论标确认性／有对照未预注册／探索性／描述性；不利结果照报 | 实验判读 |
| [`paper-outline`](skills/paper-outline) | 论文骨架：选结构模式（IMRaD／综述／思辨／政策）、长出大纲、段落论证链 claim–evidence–warrant（专补推理桥）；依作者材料一次起草一节，每句对到材料、缺的标待核 | 大纲 |
| [`academic-revision`](skills/academic-revision) | 学术润稿：依旧文校准作者声音、修改既有段落、诊断套话与空洞结构；选用 sidecar hash 与批准清单保证「只改这几段」；主张强度校准（不怂也不吹） | 初稿 |
| [`manuscript-review`](skills/manuscript-review) | 自我审查（**模拟审查**）：一桌审稿人（方法论／领域／魔鬼代言人／主编）轮审＋诚信自查＋意见分级（必改／可辩／误读） | 自审 |
| [`claim-audit`](skills/claim-audit) | 主张来源查核：优先回源核对数字、因果、比较、趋势与核心论据；定位原文、留 verdict 与 pass/review/block，不把 DOI 存在当成内容支持 | 主张查核 |
| [`thesis-defense-prep`](skills/thesis-defense-prep) | 答辩准备：论文 → 简报骨架、分层出难题（澄清／方法／理论／贡献／陷阱）、答询策略（含英文） | 答辩 |
| [`journal-fit`](skills/journal-fit) | 投稿对标：用定稿对上目标期刊的真实作者须知或会议当届投稿页（含会议分支），列出 must-fix／should-fix／待补查证；不编 venue 规范与 CCF 等级、不代决定投哪里 | 投稿 |
| [`research-figure`](skills/research-figure) | 科研图表：依真实数据用可重跑程序画论文图，规划动机例子、方法总览、主要结果三类核心图；交付前检查重叠、对齐、字级；方法示意图可用图像模型生成但须作者逐项核对，数据图绝不用图像模型画 | 图表 |
| [`review-response`](skills/review-response) | 审稿回复：每条意见固定编号，对到回应策略与稿件位置，写会议 rebuttal 或期刊回复信，最后逐条稽核有没有漏；不编结果、只承诺作者同意且做得到的修改 | 审稿回复 |
| [`research-code`](skills/research-code) | 研究代码与训练：先读既有项目、重用基线，把方法每个模组对到程序；除错照重现、根因、最小修补、验证；先量瓶颈再优化；不改评估与数据切分，没跑就说没跑 | 研究代码 |
| [`paper-watch`](skills/paper-watch) | 追新论文：依研究轮廓在叫到时扫描新论文，去重、分高中低相关、标出可能撞题；不自动排程，候选全来自真实查询 | 追新论文 |
| [`patent-draft`](skills/patent-draft) | 论文转专利初稿：先提醒公开时点，再把论文整理成技术交底书、权利要求书与说明书初稿；只用作者材料，不给法律意见，交专利代理人审改 | 专利 |
| [`systematic-review`](skills/systematic-review) | 系统性回顾：依 PRISMA 2020 先锁计画书，两个独立筛选者加研究者裁决，排除用固定代码，种子研究查漏筛，流程图数字由记录档算出 | 系统性回顾 |
| [`paper-promotion`](skills/paper-promotion) | 发表后推广：论文公开或接收后，改写成社交平台长串文、博客或公众号长文、项目页、讲解视频讲稿、代码发布 README 或政策简报草稿；先查公开时机，每句对到论文位置、强度不超过论文；不编链接与评价，不代发 | 推广 |
| [`ai-use-disclosure`](skills/ai-use-disclosure) | AI 使用揭露：盘点使用 → 抄袭／代写／辅助三分法 → 按目标机构格式生成诚实具体声明 → 留痕自证 | 揭露 |

### 收尾 · 定稿阶段

| skill | 功能 | 阶段 |
|---|---|---|
| [`citation-format`](skills/citation-format) | 引用格式整理：APA／Chicago／MLA 转换与全文统一、随文引注↔文末清单一一对应（抓孤儿）、缺栏位标注不编造；**只管格式不验真伪** | 格式 |
| [`bilingual-abstract`](skills/bilingual-abstract) | 中英双语摘要：从定稿浓缩中文摘要＋英文摘要（按英文惯例重写、非逐字翻译）＋中英关键词；只浓缩不新增、数字逐一核对 | 摘要 |

### 导航 · 书脊

| skill | 功能 | 阶段 |
|---|---|---|
| [`boya`](skills/boya) | **唯一推荐入口**：第一次呼叫后自动定位、执行下一个 skill、保存检查点；研究问题、框架、方法与取舍一律硬停等你拍板 | 导航 |
| [`research-record`](skills/research-record) | 研究项目文件：用户明确启用后，保存材料指标、人工决策、未知项与 boya checkpoint；不复制全文、不自动替用户确认决策 | 全程选用 |

## 🚀 安装

> Boya 2.0 已更换 14 个技术 ID。从 1.x 升级时不可只覆盖复制，否则旧目录会与新 skill 并存、造成重复触发；请按 [GUIDE.md 的 2.0 迁移表](GUIDE.md#boya-20-名稱遷移) 先确认并移除旧安装副本。新用户安装整套后，只需从 boya 开始。

### 方式一：BOYA Desktop（推荐）

[BOYA Desktop](https://boya-website.pages.dev/zh-hant/desktop/) 是本地优先的第一方研究工作台，已把 Boya 工作流、文件、Notebook、运行记录与证据链放在同一个界面。安装后打开研究文件夹，直接从 `boya` 开始；不用另外复制 skill。

目前公开的是 macOS Apple Silicon Preview。Windows、Intel Mac，或偏好既有 agent 的用户，请用下方手动安装方式。

### 方式二：请 agent 自动安装整套 Boya

打开 Codex、Claude Code 或 OpenCode，把这句话贴进去：

```text
帮我从 https://github.com/DylanChiang-Dev/BOYA-skills 安装全部 26 个 Boya skills，不要只安装 reference-check。请先判断目前的 agent 环境与可用的 skills 目录，说明会写入哪些路径，等我确认后再执行。
```

常见目标路径：

- OpenCode：当前工作区 `.opencode/skills/`
- Codex：全域 `~/.agents/skills/`；项目内 `.agents/skills/`；若使用 Codex 内建 `$skill-installer`，也可能写入 `$CODEX_HOME/skills/`（默认常见为 `~/.codex/skills/`）
- Claude Code：全域 `~/.claude/skills/`；项目内 `.claude/skills/`

只想安装单一技能时，才把「全部 Boya skills」改成具体 skill 名，例如 `reference-check`。

### 方式三：用安装工具（可重复执行、保留你的修改）

部分 skill 会连到仓库的 `knowledge/`（知识卡）与 `templates/`（模板），只复制 `skills/` 会让这些链接失效。安装工具会一起装好，并在更新时保留你改过的文件：

```bash
git clone https://github.com/DylanChiang-Dev/BOYA-skills.git
python3 BOYA-skills/scripts/install.py --target ~/.claude/skills --dry-run   # 先看会写哪些路径
python3 BOYA-skills/scripts/install.py --target ~/.claude/skills
```

`--target` 换成你的 agent 的 skills 目录；知识卡与模板会放在它的上一层（例如 `~/.claude/knowledge/`）。你改过的文件不会被覆盖，新版另存为 `.boya-new`；新版已删除、你也没改过的文件才会清掉。常见目录（Cursor 与 Gemini CLI 依社群工具 `skills` CLI 1.10.1 的设定，2026-12-04 查）：

| Agent | 全域 | 项目内 |
|---|---|---|
| Claude Code | `~/.claude/skills` | `.claude/skills` |
| Codex | `~/.agents/skills` 或 `${CODEX_HOME:-~/.codex}/skills` | `.agents/skills` |
| OpenCode | — | `.opencode/skills` |
| Cursor | `~/.cursor/skills` | `.agents/skills` |
| Gemini CLI | `~/.gemini/skills` | `.agents/skills` |

其他支持「以 `SKILL.md` 为入口的文件夹」的 agent，把 `--target` 指到它文件写的 skills 目录即可。也可用社群工具 `npx skills add DylanChiang-Dev/BOYA-skills --agent <agent> --skill '*'`（2026-12-04 已确认能列出全部 skill），但它只复制 skill 目录，知识卡与模板要另外照上面的方式补。

### 方式四：手动复制整套 skills

每个 skill 目录只要包含 `SKILL.md` 就能被辨识。手动复制时，也把仓库的 `knowledge/` 与 `templates/` 复制到 skills 目录的上一层（例如 `~/.claude/knowledge/`），否则 skill 里连到知识卡与模板的链接会失效。

**OpenCode 工作区安装**

```bash
git clone https://github.com/DylanChiang-Dev/BOYA-skills.git

mkdir -p .opencode/skills
cp -r BOYA-skills/skills/* .opencode/skills/
```

安装后应看到全部 26 个 Boya skills，并从 `boya` 开始。若所在环境另有全自动研究 agent，不要用它取代 Boya 的人工决策硬门。

**Codex 全域安装（所有项目可用）**

```bash
git clone https://github.com/DylanChiang-Dev/BOYA-skills.git

mkdir -p ~/.agents/skills
cp -r BOYA-skills/skills/* ~/.agents/skills/
```

若你的 Codex 明确使用 `$CODEX_HOME/skills/` 载入技能，改用：

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
cp -r BOYA-skills/skills/* "${CODEX_HOME:-$HOME/.codex}/skills/"
```

**Codex 项目安装（只给当前项目用）**

```bash
mkdir -p .agents/skills
cp -r BOYA-skills/skills/* .agents/skills/
```

装好后在 Codex 里可用 `$reference-check` 这类明确呼叫，也可以直接用自然语言触发，例如：「帮我查核这份参考文献的真伪」。

**Claude Code 全域安装（所有项目可用）**

```bash
mkdir -p ~/.claude/skills
cp -r BOYA-skills/skills/* ~/.claude/skills/
```

**Claude Code 项目安装（只给当前项目用）**

```bash
mkdir -p .claude/skills
cp -r BOYA-skills/skills/* .claude/skills/
```

装好后在 Claude Code 里直接用自然语言触发，例如：「帮我查核这份参考文献的真伪」。

## 🌐 用英文叫用

2.6.0 起，英文用户不必懂中文就能用整套 Boya（实测范围见 [`VERIFICATION.md`](VERIFICATION.md) 2026-12-13 一列）。

- **用英文叫得动**：每个 skill 的说明都有英文触发语，例如 "check my references"、"review my paper"、"take me through my research"；`ROUTER.md` 同步列出。
- **用英文回复**：共同前置新增语言规则，用户用什么语言问，就用什么语言答；必改／可辩／误读、已核实／待补这类固定标记，照 [`knowledge/en/output-glossary.md`](knowledge/en/output-glossary.md) 的英文写法。
- **英文模板与知识卡**：[`templates/en/`](templates/en) 有 17 份英文模板，[`knowledge/en/`](knowledge/en) 有英文知识卡与英文学术写作症状卡。
- **没有变的**：给 agent 读的规则主档（`SKILL.md`、`references/`）仍只有繁体中文一份，铁律、硬停与留痕要求在任何语言下都一样；skill 附带脚本的终端输出仍是中文，由 agent 转成英文回报。

英文说明见 [README.en.md](README.en.md) 与 [GUIDE.en.md](GUIDE.en.md)。

## 🏫 中国大陆高校使用注意

这套 skill 的底层方法适用于大陆硕博论文，但使用时要把**术语、数据库、引用格式和 AI 使用要求**换成本校／本院／本刊的现行规定。

### 术语对照

| 繁体 / 台湾语境 | 简体 / 大陆语境 |
|---|---|
| 文組 | 文科 / 人文社科 |
| 碩士論文 / 碩論 | 硕士论文 |
| 博碩士 | 硕博 |
| 口試 | 答辩 |
| 指導教授 | 导师 |
| AI 使用揭露 | AI 使用说明 / AI 使用声明 |
| 期刊 / 學校格式 | 学校模板 / 投稿要求 |
| 查核 | 核查 |

### 文献核查

`reference-check` 会优先使用 Crossref / OpenAlex / Semantic Scholar。它们适合核查英文期刊、预印本、部分中文文献和带 DOI 的条目，但不能覆盖所有大陆中文资料。

**API 查不到不等于文献不存在。尤其是中文期刊、专著、学位论文、会议论文、政府文件、报纸资料，必须进入人工回源流程。**

大陆语境建议的人工回源管道：

- 中文期刊：知网、万方、维普、国家哲学社会科学文献中心。
- 学位论文：知网学位论文库、学校图书馆／机构库。
- 政策文件：政府官网、部门官网、统计年鉴、政策原文。
- 专著：高校图书馆、国家图书馆、WorldCat、出版社页面。
- 核心来源判断：CSSCI、北大核心、AMI、人大复印报刊资料等只能作为来源层级线索，不能替代回源阅读。

使用原则：

- `✅ 已核实` 只代表文献存在且书目信息基本匹配。
- `❓ 待人工` 不是"假的"，而是需要你去数据库、图书馆或原文页面确认。
- 引用是否真的支持你的论点，必须回到原文阅读，不能只看标题、摘要或 AI 总结。

### 引用格式

大陆高校论文格式优先级：

```text
学校 / 学院模板 > 导师要求 > 期刊投稿要求 > 通用格式
```

若学校要求 GB/T 7714，以学校模板为准。`citation-format` 目前主要提供通用格式整理能力；使用时应把学校模板、学院格式要求或一条正确示例交给 agent，让它按你的目标格式整理。

注意：

- APA / Chicago / MLA 示例只作为通用能力，不默认适用于所有大陆论文。
- 中文文献、英文文献是否分区，排序方式、标点、作者名格式，都以学校模板为准。
- 格式排好不等于文献查证完毕。建议先用 `reference-check` 核查，再用 `citation-format` 排格式。

### AI 使用说明

大陆高校和期刊对 AI 使用的要求正在快速变化，本库不预设统一答案。使用 `ai-use-disclosure` 时，应提供学校、学院、课程或期刊的最新原文要求。

本库只帮助你诚实说明：

- 哪些环节用了 AI；
- AI 做了什么；
- 你自己做了什么判断、修改和核实；
- 是否保留了对话、版本、查证记录。

本库不帮助：

- 规避 AIGC 检测；
- 隐藏 AI 使用痕迹；
- 把整篇代写包装成轻度润色；
- 编造不存在的学校政策或期刊要求。

## 🔬 实测案例

1.0 的工作流都拿**真实研究材料**跑过、把暴露的坑写回规则——多数用在作者自己那本硕士学位论文上，是一条工作流全链的真实示范。

Boya 不替 skill 标 Draft／Beta／Stable，改版就升版（2026-12-18 起）。之后新增的 skill 与功能跑过哪些材料、哪些还没跑，照实记在 [`VERIFICATION.md`](VERIFICATION.md)。

| # | 案例 | 一句话战果 |
|---|---|---|
| 001 | [reference-check 查作者硕论](examples/2026-06-12-master-thesis-case.md) | 47 笔全量查核，抓到 **3 笔 DOI 贴错**、1 笔拆名、11 笔出处不全，附公开勘误表 |
| 002 | [literature-analysis 整理硕论文献](examples/2026-06-13-litmatrix-thesis-litreview.md) | 5 篇异质文献分群做矩阵；暴露「引用语境≠主题／异质语料分群」 |
| 003 | [manuscript-review 审教学稿](examples/2026-06-13-selfreview-teaching-chapter.md) | 暴露「文稿类型错配／证据-宣称规模不相称／绝对宣称」 |
| 004 | [thesis-defense-prep 模拟硕论答辩](examples/2026-06-14-defenseprep-thesis.md) | 分层出真考题；暴露「论文阶段误判／漏质性可推论性」 |
| 005 | [research-question 磨「两岸关系」题](examples/2026-06-14-topicrefine-cross-strait.md) | 在「日台非官方安全」踩出可行性红灯（资料闭门），示范换做法保住问题 |
| 006 | [research-design 检视硕论设计](examples/2026-06-14-methoddesign-thesis.md) | 暴露「对象分层要想清楚／AI 扮受访者太乖」 |
| 007 | [paper-outline 检视硕论骨架](examples/2026-06-14-outlinebuilder-thesis.md) | 暴露「完整性幻觉（齐全≠论证线）／warrant 缺席」 |
| 008 | [academic-revision 扫硕论 AI 腔](examples/2026-06-14-styletune-thesis.md) | 一本谈 GenAI 的论文绪论本身读起来像 AI 生成；暴露「AI 腔的专业伪装」 |
| 009 | [ai-use-disclosure 处理重度 AI 协作声明](examples/2026-06-14-aidisclosure-heavy-ai-use.md) | 暴露「重度使用时 AI 不敢说」 |
| 010 | [bilingual-abstract 生硕论中英摘要](examples/2026-06-14-abstractbilingual-thesis.md) | 抓到「官方关键词中英本身不对齐／『显著』是统计词别照搬」 |
| 011 | [citation-format 排硕论参考文献](examples/2026-06-14-citeformat-thesis.md) | 坐实「先验后排——未查核清单＝错资料的漂亮包装」 |
| 012 | [boya（原 research-roadmap）导航完整研究工作流](examples/2026-06-14-researchroadmap-workflow.md) | 抓到最大退化「目录朗读机」——要依产出物倒推、非按线性顺序 |
| 013 | [journal-fit 对标作者硕论与《公共行政学报》](examples/2026-06-18-venuefit-thesis-jpa.md) | 坐实「不编作者须知」与「学位论文转期刊先判文稿类型」，作为 journal-fit 首轮实测 |
| 014 | [theoretical-framework 定锚日台半导体框架](examples/2026-06-21-framework-jasm.md) | 固化理论框架定锚：不堆框架沙拉、不编承重文献、硬 GATE 让研究者拍板主框架 |
| 015 | [paper-outline 搭 silicon sampling 思辨型大纲](examples/2026-06-27-outlinebuilder-silicon-sampling.md) | 正向搭骨架实测 topic-sentence 前置，撞出思辨型两坑：让步句冒充主题句、段主题句覆读章论点 |
| 016 | [literature-search 中文题全链探勘](examples/2026-06-30-litdiscovery-genai-assessment-taiwan.md) | 中文精准题名反查命中真实 DOI，补齐「中文题探勘→候选分层→venue 待查」全链 |
| 017 | [theoretical-framework 台湾碳费政策分析框架](examples/2026-06-30-framework-carbon-fee-policy.md) | 补足政策分析型分流：政策问题、分析维度、评估准则、政策代价与 GATE 全跑通 |
| 018 | [journal-fit 对标 JALT 英文高教评量稿](examples/2026-06-30-venuefit-jalt-genai-assessment.md) | 核 JALT submissions page，坐实文章页不等于作者须知、AI 揭露与 APA 7 必须回真实来源 |
| 019 | [claim-audit 查台湾碳费主张＋批准后局部修订](examples/2026-07-14-claim-audit-carbon-fee.md) | 一笔费率 supported、一笔方法宣称 unsupported 直接 block；只改批准的 1/3 区块，原稿不覆盖 |
| 020 | [research-record 续接碳费政策案例＋boya 新手走查](examples/2026-07-14-research-record-boya-onboarding.md) | 材料只存指标、决策分 pending/confirmed、未知仍 open；新手信息已齐时不重问 |
| 021 | [experiment-design／experiment-analysis 体检 Nature 的 AI 科研实验](examples/2026-12-02-experiment-review-robin.md) | 抓到「提示词相同但一边看过前一轮实验结果」与「提示为评分任务专写」两处不对齐；改写「没预注册就全标探索性」过粗的规则 |

## 🧱 设计原则

- **人类在环（human-in-the-loop）**：全库最高原则——流程会自动接力唤起下一步，但每个「只有你能决定」的关卡都硬停下来等你拍板。这是 boya 与「全自动论文机」的分界，底下其余原则都服务于它。
- **单文件 skill**：每个 skill 一个 `SKILL.md`，看得懂、改得动，欢迎 fork 改造成你的领域版本。
- **不编造**：所有 skill 内建「查无即标注、不确定即说明」的硬规则。
- **用—磨—写**：每个 skill 都先拿真实材料跑、把坑写回规则，才升版号——不闭门造框架。
- **中文优先、英文可用、文理兼修**：为华语研究场景设计（含台湾学术环境的引用与政策语境），2.6.0 起可用英文叫用并以英文产出；人文社科的访谈、文本与政策研究，和理工、计算研究的实验与评测，都有对应流程。
- **事先写死、如实报告**：实验先锁定判定规则再正式跑，锁定后的改动留偏离记录，没通过的结果照写。
- **轻量参考层**：`VERIFICATION.md` 汇总实测证据，`knowledge/` 放 venue、中文学术写作与大型语言模型实验的速查卡，`templates/` 放可填空论文与答辩骨架；两者各有 `en/` 英文版。
- **可验证版本契约**：`skills-manifest.json` 固定版号、26 个技术 ID、角色与工作流顺序，供 Desktop、网站与书稿同步检查。
- **不做重型自动化框架**：不引入 `_shared/` fragments、`manifest.yaml` 分片载入、多 agent 长跑 orchestrator；除非某个 skill 真的长到不可读，才把少量共用材料外移。

## 💬 加入讨论

Bug、公开问题与功能建议请使用 [GitHub Issues](https://github.com/DylanChiang-Dev/BOYA-skills/issues)。Telegram 群维持免费交流；需要作者直接提供安装、使用答疑与版本更新导读，可加入 [BOYA 作者答疑群（¥199／年）](https://boya-website.pages.dev/zh-hant/community/)。Skills 本身始终依 MIT 免费提供。

## ⭐ Star 趋势

如果这个仓库帮到你，按颗星——让更多卡在论文里、身边没有人可商量的研究生看到它。

[![Star History Chart](https://api.star-history.com/svg?repos=DylanChiang-Dev/BOYA-skills&type=Date)](https://star-history.com/#DylanChiang-Dev/BOYA-skills&Date)

## 🏷️ 版本策略

| 版号 | 意义 |
|---|---|
| `0.0.X` | 打磨轮——任何 skill 经实测修订一轮，尾号 +1 |
| `0.X.0` | 新 skill 发布或工作流结构调整，中号 +1 |
| `1.0.0` | 全套 skill 稳定版 |
| `2.0.0` | 直白技术 ID、博雅单入口接力、结构化模型回归与确定性查询工具 |
| `2.1.0` | 主张回源查核、选用研究文件、批准后局部修订与逐题新手路由；全套增至 17 个 skill |
| `2.2.0` | 文理兼修：新增实验设计与预注册、实验记录与结果判读（Draft）；博雅按研究类型分路、过关清单与独立核对；大型语言模型实验检查卡；全套增至 19 个 skill |
| `2.3.0` | 写论文工具链：新增审稿回复、科研图表、研究代码、追新论文、系统性回顾、论文转专利初稿六个 skill（Draft）；大纲可依作者材料一次起草一节；会议稿审查、投稿档检查、全文一致性与 LaTeX 检查等工具；写论文用的 10 个 skill 通过模型实测；安装工具与隐私检查；全套增至 25 个 skill |
| `2.4.0` | 主张强度校准：学术润稿可双向检查说太弱与说过头、比对原稿与改稿、全文逐节盘点；审稿回复、双语摘要、自我审查、投稿对标与大纲补相应规则；实验设计管线校准、结果归因检查、修稿与验收分开、查核分层结论（皆 Draft） |
| `2.5.0` | 科研图表模板库：36 个原创图表模板（8 个另有 R 版，附示例数据与预览）、选图前先摸清资料、两种画法比较、最终宽度字级换算与图集清单对帐（皆 Draft）；新增 Best-Paper-Writing-Skill 借鉴评估 |
| `2.6.0` | 英文叫用：25 个 skill 加英文触发语，共同前置新增语言规则（用户用什么语言就用什么语言回复）；新增英文固定标记对照、17 份英文模板、英文知识卡与英文学术写作症状卡；英文路由小测验与每个 skill 一个英文案例；四语 README 对齐、新增英文使用手册（皆 Draft） |
| `2.7.0` | 取消 Draft／Beta／Stable 验证状态，改版就升版，跑过什么照实记在验证记录；投稿对标新增公开 LaTeX 源文件前的清理检查（藏起来的段落、作者批注、旧文件、`.git`）；科研图表的检查工具加查整张位图、四周空白与图中字比图注小太多 |
| `2.8.0` | 新增发表后推广（论文公开后起草社交平台贴文、博客、项目页、讲稿与代码说明，先查公开时机、主张不超过论文、不代发），全套增至 26 个 skill；选用的 ML 会议风格包（写作检查与作图样式，只给建议）；主张查核加长稿逐段查核 |
| `2.9.0` | 新增成果记录：用程序画图、做表时，旁边自动留一份记录，记下指令、数据与程序的哈希、软件包版本，之后可核对哪个文件变过；新增交付前查错：依次核对成果记录、数字、图表、引文与原始材料、引用真伪、来源是否支持主张，只列问题、不改文件 |
| `2.9.1` | 用两个模型实跑交付前查错后的修正：查错一轮只交清单、百分比要写出算式才算核对、查询缓存不再写进研究文件夹、跑程序做表时会自动留成果记录且不重复用户贴出的密码 |

每个版本打 git tag，CHANGELOG 记在 [`MEMORY.md`](MEMORY.md#changelog)。

## 📄 授权与致谢

**MIT License**（版权人 Dylan Chiang 蒋涛）——可自由使用、修改、再发布（含商用），保留版权声明即可。

工作流思路受以下公开项目与研究启发，特此致谢：

- [**academic-research-skills**](https://github.com/Imbad0202/academic-research-skills)（ARS）—— 诚信闸门与引用核验的理念方向
- [**Supervisor-Skills**](https://github.com/HKUSTDial/Supervisor-Skills)（HKUST）—— 把导师判断编码成 skill、投稿前自审（模拟审查）的立意
- [**RW Research Skill**](https://github.com/rolandwonglonam/rw-research-skill)（Roland Wayne）—— 研究状态文件、主张回源查核、hash 局部修订与逐题新手路由的理念启发；Boya 依自身人类在环边界与 MIT 规范原创重写，未复制其 Apache-2.0 文字或程序
- **The AI Scientist**（Lu et al., 2024, [arXiv:2408.06292](https://arxiv.org/abs/2408.06292), Sakana AI）—— 全自动化研究的失败模式
- **Zhao et al.（2026）** —— 对幻觉引用的大规模实证
- [**EvoScientist**](https://github.com/EvoScientist/EvoScientist)（Apache-2.0）—— 「先定验收清单、由独立检查者核对、最多重做三轮」与「从用过的经验整理技能修改提案、人批准才生效」两个做法的理念启发；Boya 依人类在环边界原创重写，未复制其文字或程序
- **Gottweis et al.（2026）**, *Accelerating scientific discovery with Co-Scientist*, Nature, [doi:10.1038/s41586-026-10644-y](https://doi.org/10.1038/s41586-026-10644-y) —— 候选两两辩论比较并交换顺序以减少位置偏差、研究者的想法一起参赛，以及把假设拆成前提逐条验证的做法
- **Ghareeb et al.（2026）**, *A multi-agent system for automating scientific discovery*, Nature, [doi:10.1038/s41586-026-10652-y](https://doi.org/10.1038/s41586-026-10652-y) —— 拿掉文献检索后参考文献大量编造的对照证据、AI 代跑多步分析的正确率限制，以及与一般现成工具同场比较的做法
- **Aygün et al.（2026）**, *An AI system to help scientists write expert-level empirical software*, Nature, [doi:10.1038/s41586-026-10658-6](https://doi.org/10.1038/s41586-026-10658-6) —— 大量自动搜寻版本时另留测试数据、排除评分信息泄漏的做法
- [**academic-claim-calibration**](https://github.com/Qin-jiahao/academic-claim-calibration)（Qin-jiahao，MIT）与其上游 [**anti-defensive-writing-Skill**](https://github.com/Adkid-Zephyr/anti-defensive-writing-Skill)、[**oral-paper-skill**](https://github.com/Adkid-Zephyr/oral-paper-skill)（Adkid-Zephyr）—— 主张强度双向校准、逐句处理标记、原稿／改稿强度比对的理念启发；Boya 原创重写，不采上游「换评价维度、不说输」等选择性报告做法
- **Nam, Yoon, et al.（2026）**, *ScientistTwo: Pioneering the Human Knowledge Frontier with Autonomous AI*, [arXiv:2609.19644](https://arxiv.org/abs/2609.19644)（Google Cloud AI Research）—— 用公开模型校准评估流程、提升要归到提出的设计而非通用技巧、修稿用与验收用的审读分开、完整性稽核分层的做法；其全自动闭环流程与 Boya 的人类在环原则相反，不采用
- [**vivid-illustration-skill**](https://github.com/yjz211/vivid-illustration-skill)（yjz211）—— 选图前先看资料、先比两种画法、统计图层要有资料依据、以最终宽度换算字级、修图最多三轮、架构图出两个候选交作者选等绘图做法的理念启发；对方授权禁止衍生作品，Boya 只借方法、原创撰写，未复制、翻译或改写其文字、程序、模板、色板与素材
- [**FriendsDontLetFriends**](https://github.com/cxli233/FriendsDontLetFriends)（Chenxin Li，MIT）—— 「哪些图不要这样画、该改用什么」的选图检查（平均差不要只用长条、小样本不画小提琴、单向资料不用发散色阶、热图要重排并查极端值、少用圆饼图）的理念启发；Boya 图表模板库的程序、示例数据与预览图皆为原创
- [**writing-guide**](https://github.com/zlab-princeton-internal/writing-guide) 与 [**figure-guide**](https://github.com/zlab-princeton-internal/figure-guide)（Zhuang Liu，Princeton）—— 公开 LaTeX 源文件前的清理检查、矢量图与图中字不小于图注等画图规则、选用的 ML 会议风格包，以及发表后推广的理念启发；对方无授权文件，Boya 只借思路、原创撰写与实现，未复制其文字与示例图
- [**Claude Science**](https://www.anthropic.com/news/claude-science-ai-workbench)（Anthropic）—— 成果可追溯、交付前由另一双眼睛查错的理念启发；只读过官方介绍，Boya 的记录脚本与查错顺序表均为原创，且只列问题、不自动改稿
- [**彭思达公开研究笔记**](https://pengsida.notion.site/c1a22465a0fa4b15a12985223916048e) —— 论文段落写作方法（主题句前置、反向大纲）的理念启发；仅借鉴方法理念，规则与行文原创重写

> 仅借鉴理念方向与问题意识，**提示语、结构、案例全部原创自制**——零内容转述、不抄 prompt、不用截图。这份分寸，也是本库坚持的学术诚信。
