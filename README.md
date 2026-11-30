# Research & Paper Conductor (`research-paper-conductor`)

> **一套面向科研同学的“课题推进 → 因果实验 → 论文架构 → 多轮审稿防碎片化收敛 → 原生模板与投稿门户预检”全流程主控 Skill**  
> An end-to-end **Scientific Research Progression & Academic Paper-Writing Conductor Skill** for **OpenAI Codex**, **Claude Code**, **Google Antigravity**, and **Cursor**.

---

## 为什么做这套 Skill？（解决科研用 AI 最痛的 6 个真问题）

很多同学在用大模型辅助科研和写论文时，经常踩进这些坑：
1. **“A + B 硬凑包装”与局部失效恐慌**：还没找到真正的核心权衡（Structural Tension）就开始堆文字；遇到某个参数区间效果持平或变差，要么焦虑掩盖，要么塞满“本文只是初步探索”之类的心虚免责套话。
2. **代码与论文“两张皮”漂移**：代码里的归一化常数、时间步偏移（$k$ vs $k-1$）、数值正则项 `1e-8`、平局决胜（tie-breaking）规则或随机种子筛选，和正文公式/表格对不上。
3. **前两页立不住、图文割裂**：摘要和引言像教科书综述，前两页读完抓不住硬核贡献；图注只是“图 2 展示了结果”，字号在单/双栏缩放后模糊重叠。
4. **多轮审稿把好文章改碎成“补丁百衲衣”**：经历导师修改 + 多轮严苛 AI/同行模拟审稿后，一轮接一轮往正文塞括号解释和防御性定语，导致句式臃肿、主线湮没、篇幅爆表。
5. **偷改官方 LaTeX 模板与假文献翻车**：超页数时 AI 偷偷加 `\linespread{0.94}`、`\vspace{-3mm}` 或改页边距，可能违反目标期刊格式要求；参考文献混入错误卷期页码、未引用条目或已正式发表却仍引旧版 arXiv。
6. **投稿最后一公里踩坑**：Cover Letter 称呼未经核对、Highlights 超过目标期刊字符上限、线上关键词上限与正文不一致、`LaTeX_source.zip` 漏 `.bbl` 或误打包内部草稿。

`research-paper-conductor` 将上述全链路经验沉淀为一套**“可独立开箱即用 + 可按需联动公开的配套科研 Skill + 自带零依赖 Python 预检脚本”**的主控工作流。

---

## 一键安装指南（支持主流 AI 科研工具）

### 方式 1：在 OpenAI Codex（桌面端 / CLI）中安装
如果当前 Codex 环境提供 `skill-installer`，可请求安装：
```text
请用 $skill-installer 帮我安装这个科研论文主控 Skill：
https://github.com/bubble0911/research-paper-conductor/tree/main/skills/research-paper-conductor
```
或者在终端运行：
```bash
python ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --repo bubble0911/research-paper-conductor \
  --path skills/research-paper-conductor
```

### 方式 2：通过第三方 `skills` CLI 安装（先核对目标工具支持）
```bash
npx skills add bubble0911/research-paper-conductor
```

### 方式 3：纯 Git 克隆复制（无需 Node.js，Windows / macOS / Linux 通用）
```bash
git clone https://github.com/bubble0911/research-paper-conductor.git
```
第三方安装器会执行外部代码；先检查来源、许可和安装选项。本仓库不自动安装配套工具，也未逐一测试所有客户端。

然后将仓库内的 `skills/research-paper-conductor` 文件夹复制到你对应工具的本地 `skills` 目录即可：
- **Codex**: `~/.codex/skills/research-paper-conductor`（Windows 为 `%USERPROFILE%\.codex\skills\research-paper-conductor`）
- **Claude Code**: `~/.claude/skills/research-paper-conductor`
- **Google Antigravity**: `~/.gemini/antigravity/skills/research-paper-conductor`

---

## 科研实战全流程：6 大高频场景怎么用？（直接抄作业 Prompt）

安装后，你既可以在对话里显式点名（如 Codex 中输入 `$research-paper-conductor`，或在 Claude / Antigravity 中说 `使用 research-paper-conductor`），也可以在具体科研阶段直接按下面 6 个场景提问：

### 场景 1：课题推进、寻找核心张力与“局部失效”转化（适用于需要澄清研究问题时）
> **适用时刻**：刚有初步想法或跑出第一批结果，不确定创新点够不够硬，或者方法在某个边界工况（如极低噪声/高稠密区）没有优势。
```text
使用 research-paper-conductor 帮我做选题与机制压力测试：
1. 这是我们目前的 baseline、改进思路和初步实验现象（包括在 XX 区间表现持平/退化的情况）；
2. 请站在顶刊副主编视角挑出最致命的拒稿理由（Kill Argument），帮我提炼具体知识缺口或有依据的结构性权衡，而不是写成 A+B 拼盘；
3. 严格区分哪些量是在线可部署的（Tier A）、哪些只是离线真值诊断量（Tier B）、哪些是定理充分条件（Tier C），并告诉我下一步最关键的 1 个补强实验或命题是什么。
```

### 场景 2：设计“最小可识别因果消融实验” & 代码–论文逐项对齐核查
> **适用时刻**：准备补实验，或者代码已经跑通、准备定稿锁数，防止审稿人质疑对比不公平或公式和代码不一致。
```text
使用 research-paper-conductor 审计我们的实验设计与代码一致性：
1. 在明确独立实验单位与公平资源约束后，帮我设计能区分机制作用的最小对照；适用时采用配对种子和消融阶梯（Ablation Ladder）；
2. 逐行比对 code/ 与 manuscript/ 中的公式、时间下标、归一化系数、数值保护项（epsilon / clipping / tie-breaking）及样本筛选规则，列出所有潜在的代码-论文漂移并修正。
```

### 场景 3：拯救混乱文件夹 + 搭建“黄金前两页漏斗”与初稿架构
> **适用时刻**：手头堆了好几版草稿和脚本，准备面向具体期刊/会议（如短文 Letter 或长文 Regular Paper）正式动笔。
```text
使用 research-paper-conductor 先辨认权威底稿和材料来源，保留原目录；持续项目建立或复用 GOAL.md（目标期刊/会议：<名称与已核实的格式要求>）。
先明确开篇的问题、文献差别、核心贡献和证据，再按目标文体提出标题、摘要与引言方案。段落数和篇幅服从论证与期刊要求，不套固定漏斗。
```

### 场景 4：主文图表与补充材料（Supplement）协同设计及视觉质检
> **适用时刻**：规划论文需要几张图、改图注、或者需要把繁琐引理和超参扫描剥离到补充材料。
```text
使用 research-paper-conductor 审计我们的全部图表与补充材料分工：
1. 确保每张图只承担一个清晰的论证职责，检查正文、坐标轴标签、图注中的符号与单位是否 100% 一致；
2. 将编译后的 Manuscript.pdf 和 Supplementary_material.pdf 渲染为高清图片逐页目检：排查单/双栏印刷尺度下的字号过小、图例遮挡、色盲/黑白打印不可辨识问题；
3. 删除任何空洞的心虚免责套话，改为带明确定义域的正向精确陈述。
```

### 场景 5：多轮模拟审稿 + “干净底稿一次性合成法”（防止把好论文改碎！）
> **适用时刻**：收到了导师/师兄改过的顺畅底稿，又跑了好几轮严苛 AI 审稿或收到了审稿人意见，担心一轮轮打补丁把文章改得支离破碎。
```text
使用 research-paper-conductor 的“四桶审稿分流 + 干净底稿一次性合成法”：
1. 汇总目前所有审稿意见，严格按四个桶分类：
   - 桶 1（真硬伤：正文必改，如量词漏洞、代码不一致、漏引错引）
   - 桶 2（有效细节：按其对理解和复现的影响，放在正文或补充材料）
   - 桶 3（表达歧义：在首次定义或相关论证处改清楚，篇幅以解释充分为准）
   - 桶 4（不适用或缺乏依据：给出理由；如揭示真正缺口则重新分类）
2. 以我们最顺畅的干净底稿为唯一基准，一次性把确认采纳的改动无痕合入，保持原有自然行文节奏，绝不破坏官方排版模板。
```

### 场景 6：零魔改压页数、Crossref 文献逐条核验与投稿系统最后一公里预检
> **适用时刻**：定稿准备上传投稿系统（Editorial Manager / ScholarOne / OpenReview 等）。
```text
使用 research-paper-conductor 执行投稿前全套闸门预检：
1. 核对官方模板和允许的配置，不用未经允许的挤版办法掩盖超页；通过精简重复表述、调整图文分工等合法方式满足篇幅；
2. 运行 paper_preflight.py 筛查源码和引用问题、查询 DOI 元数据，再人工核对作者、卷页、版本与实际引用含义；脚本启发式匹配不等于文献已完整核验；
3. 按现行指南核对投稿信、Highlights、关键词和声明；源码包如需提交，另用实际 LaTeX 引擎在隔离目录试编译。比对本地定稿、门户字段与门户下载的审稿 PDF，再由作者确认提交。
```

---

## 内置零依赖命令行预检工具（`scripts/`）

无需安装任何第三方 Python 包（仅依赖 Python 3.9+ 标准库，面向 Windows / macOS / Linux；客户端和外部工具需分别验证）：

```bash
# 1. 初始化五区项目结构（manuscript / supplement / code / outputs / internal_qa）与 GOAL.md 宪章
python skills/research-paper-conductor/scripts/paper_preflight.py init-charter \
  --project-dir ./my-paper --title "Working Title" --venue "Target Venue"

# 2. 检查 LaTeX 是否存在偷改行距/边距/负间距黑客操作、漏引/未引文献、顺序错乱及编译警告
python skills/research-paper-conductor/scripts/paper_preflight.py audit-latex \
  --tex ./manuscript/main.tex --log ./manuscript/main.log

# 3. 联网调用 Crossref / DataCite 逐条核验参考文献 DOI、标题匹配度及 arXiv 是否已有正式发表版
python skills/research-paper-conductor/scripts/paper_preflight.py verify-bib \
  --input ./manuscript/references.bib --out ./internal_qa/bib_audit.json

# 4. 检查最终投稿文件夹或 LaTeX_source.zip（可配置 Highlights 限制、内部草稿及本机路径）
python skills/research-paper-conductor/scripts/paper_preflight.py check-package \
  --path ./LaTeX_source.zip --highlights ./Highlights.docx

# 5. 查看本机已安装的配套公开配套科研 Skill，并生成推荐选装命令
python skills/research-paper-conductor/scripts/install_companions.py --list --print-commands
```

---

## 推荐搭配安装的公开配套科研 Skill 清单（可选增强）

`research-paper-conductor` **本身完全可以独立运行**；但如果你同时安装了以下公开配套科研 Skill，主控 Skill 指导 AI 按 `L0–L3` 选择相关段落，不是自动插件调度器，并统一协调文风与版式防止冲突。建议同学们按需分批选装：

### 第一组：研究、文档和表达工具（按任务选用）
| 配套 Skill 名称 | 上游仓库地址 | 核心协同作用 | 一键安装命令（`npx skills`） |
| :--- | :--- | :--- | :--- |
| **ARIS 科研全栈审计**<br>(`novelty` / `kill-argument` / `proof-audit` / `experiment-plan` / `claim-audit`) | [wanshuiyin/Auto-claude-code-research-in-sleep](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) | 模拟编辑的关键异议、近邻文献机制差分表、定理量词/定义域查错、单因子因果消融设计 | `npx skills add wanshuiyin/Auto-claude-code-research-in-sleep` |
| **Academic Research Skills**<br>(`academic-writing` / `academic-review`) | [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) | LaTeX 定理/伪代码/BibTeX 规范化、文献核验、审稿意见逐点回复矩阵 | `npx skills add Imbad0202/academic-research-skills` |
| **Anthropic 官方文档组件**<br>(`pdf` / `docx`) | [anthropics/skills](https://github.com/anthropics/skills) | 将编译 PDF 渲染成高清图做版面目检；精准编辑 `Cover_letter.docx` 与 `Highlights.docx` | `npx skills add anthropics/skills` |
| **Humanizer 去 AI 腔润色** | [blader/humanizer](https://github.com/blader/humanizer) | 在锁死全部公式、数据、引用与边界条件的前提下，终轮消除生硬 AI 腔与空洞连接词 | `npx skills add blader/humanizer` |

### 第二梯队：科研图表、架构框图与视觉层级增强包
| 配套 Skill 名称 | 上游仓库地址 | 核心协同作用 | 一键安装命令（`npx skills`） |
| :--- | :--- | :--- | :--- |
| **Nature Figure Skill** | [jing1312/nature-figure-skill](https://github.com/jing1312/nature-figure-skill) | 多子图高密度排版、视觉层级规划、单双栏印刷字号标尺 | `npx skills add jing1312/nature-figure-skill` |
| **Nature Skills Suite** | [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills) | 高影响力凝练表达、图表叙事质检、审稿回复沟通策略 | `npx skills add Yuan1z0825/nature-skills` |
| **Orchestra AI Research Skills** | [Orchestra-Research/AI-Research-SKILLs](https://github.com/Orchestra-Research/AI-Research-SKILLs) | 出版级 Matplotlib / PGFPlots / TikZ 绘图规范与脚本-图表溯源审计 | `npx skills add Orchestra-Research/AI-Research-SKILLs` |
| **FigGenie Paper Diagram** | [Sleepy-Avacado/FigGenie-paper-diagram-skill](https://github.com/Sleepy-Avacado/FigGenie-paper-diagram-skill) | 可编辑矢量方法框图/系统结构图绘制与文本框防碰撞检测 | `npx skills add Sleepy-Avacado/FigGenie-paper-diagram-skill` |

### 第三梯队：定量统计、符号推导与段落逻辑进阶包（按需选装）
- **K-Dense Scientific Agent Skills** ([K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills))：配对非参数检验/置信区间、SymPy 符号运算核验、混淆变量排查与色盲安全配色。
- **SciPilot Writing & Figure Lint** ([Haojae/scipilot-writing-skill](https://github.com/Haojae/scipilot-writing-skill) / [scipilot-figure-skill](https://github.com/Haojae/scipilot-figure-skill))：分章节写作静态检查与常见作图陷阱扫描。
- **Wenyu Academic Writing & Research Hub** ([WenyuChiou/academic-writing-skills](https://github.com/WenyuChiou/academic-writing-skills) / [research-hub](https://github.com/WenyuChiou/research-hub))：段落主题句契约推进与按“假设失效边界”组织文献综述。
- **Nobel Skill** ([limi124/nobel-skill](https://github.com/limi124/nobel-skill))：第一性原理反包装挑刺，检验每个模块是否具有结构必要性。

---

## Repository Structure / 仓库结构

```text
research-paper-conductor/
├── README.md
├── LICENSE
└── skills/
    └── research-paper-conductor/
        ├── SKILL.md                                         # 主控入口与阶段路由规则
        ├── agents/
        │   └── openai.yaml                                  # Codex 桌面端 UI 卡片元数据
        ├── scripts/
        │   ├── paper_preflight.py                           # 零依赖 LaTeX/Bib/投稿包/Highlights 预检 CLI
        │   └── install_companions.py                        # 配套公开配套科研 Skill 状态检测与安装口令生成
        ├── references/
        │   ├── 01_research_progression_and_framing.md       # 选题打磨、双边张力、三层可观测性与失效边界转化
        │   ├── 02_experiments_and_code_paper_parity.md      # 单因子因果消融设计与代码-公式-图注一致性审计
        │   ├── 03_manuscript_architecture_and_figures.md    # 黄金前两页漏斗、去防御性套话与图文/附件协同
        │   ├── 04_review_triage_and_antifragmentation.md    # 四桶审稿分流与“干净底稿一次性合成法”防碎片化
        │   ├── 05_template_bib_and_submission_gates.md      # 零魔改原生模板、Crossref 核验与投稿系统防坑清单
        │   ├── 06_companion_skills_matrix.md                # 12 套公开配套 Skill 协同矩阵与防冲突准则
        │   └── 07_prompt_recipes_zh_en.md                   # A–K 十一类高频科研场景中英双语提问模板
        └── assets/
            ├── GOAL_TEMPLATE.md                             # 动态演进项目宪章模板
            └── CLAIM_EVIDENCE_MATRIX_TEMPLATE.md            # 主张-证据-代码逐项对齐矩阵模板
```

---

## English Quick Start

1. **Install**:
   - **Universal CLI**: `npx skills add bubble0911/research-paper-conductor`
   - **Codex**: Ask Codex to install `https://github.com/bubble0911/research-paper-conductor/tree/main/skills/research-paper-conductor`
   - **Manual**: Copy `skills/research-paper-conductor` into `~/.codex/skills/`, `~/.claude/skills/`, or `~/.gemini/antigravity/skills/`.
2. **Use Across Any Research Phase**:
   - **Frame & Stress-Test**: Sharpen a structural trade-off tension, separate online vs. oracle quantities, and turn negative boundary regimes into honest mechanistic diagnostics.
   - **Verify Experiments & Code**: Design paired single-factor ablations and audit exact line-by-line parity between code and manuscript equations.
   - **Draft, Converge & Submit**: Build a sharp Front-Two-Page Funnel, synthesize multi-round reviews cleanly onto a single baseline without patch-fragmentation, preserve untouched publisher LaTeX templates, and run `paper_preflight.py` before uploading to the submission portal.

## Scope, checks, and licensing / 使用边界

- `audit-latex` 只解析常见静态命令与已有日志，不负责编译、展开全部 TeX 宏或检查门户。版式匹配默认是待核警告；确认期刊禁止后可用 `--strict-template`。
- `verify-bib` 的标题匹配只是候选核验；作者、卷页、版本和引用是否支持论点仍需人工核对。网络不可达不等于 DOI 不存在。
- `check-package` 默认自动区分本 Skill 源码树与投稿包；源码中的检查规则和示例词不会被当作正文泄漏。隐私路径及 `--forbid-pattern` 在两种模式下均检查；可用 `--profile submission` 强制投稿模式。非文本、嵌套压缩包及文档元数据需另查，警告不是已通过。
- Highlights 默认参数为 3–5 条、每条 85 字符，是可覆盖的预设，不是通用规范。按目标要求设置 `--min-highlight-bullets`、`--max-highlight-bullets`、`--max-highlight-chars`。
- 配套目录中的名字只用于发现候选，不证明来源、完整安装或许可。上游仓库分别遵循其自身许可证，本仓库的 MIT 许可不涵盖那些文件。

## License

This repository is released under the [MIT License](./LICENSE). Linked third-party projects retain their own licenses.
