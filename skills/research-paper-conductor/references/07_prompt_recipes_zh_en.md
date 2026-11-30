# Module 07 — Ready-to-Use Scenario Prompt Recipes (中文 & English, A–K)

Researchers get the highest-precision help when prompts specify **current state, authoritative inputs, allowed actions, and the exact decision/artifact needed**—rather than simply asking *"write me a paper"*. Replace `[bracketed]` placeholders with your own project details.

---

### A. Rescuing a Messy Project Folder Mid-Stream (`中途接手混乱项目`)
- **中文**：
  > 请从我当前的阶段直接接手，不要重跑整套无关流程。材料在 `[目录路径]`，本轮目标是 `[具体目标]`。请先只读梳理正文、补充材料、实验数据、代码与历史审稿意见的生成与派生关系，指出当前权威底稿和仍存冲突的候选版本（不要仅凭文件名 `final` 或修改日期自动判定）。给我一张简明版本来源表和下一步最高价值动作；未经确认不删除或移动原件。
- **English**:
  > Pick up from our current stage without restarting unrelated workflow steps. Materials are in `[path]`, and our goal is `[goal]`. Read-only inspect the lineage across manuscript drafts, data, code, and review notes; identify the authoritative baseline and any conflicting candidates (do not judge solely by `"final"` filenames or modification timestamps). Output a concise provenance index and the highest-value next action without moving or deleting originals.

### B. Stress-Testing Whether an Idea Is Worth Pursuing (`判断一个 Idea 值不值得推进`)
- **中文**：
  > 我关注的问题是 `[科学/工程问题]`，拟采用的机制是 `[核心思路]`，目前已知最接近的工作是 `[相关文献或留空]`。请先检索并对比最可能同质化的近邻工作，严格区分已有常规工具、我们的具体新增机制与潜在新结论；提炼具体知识缺口；有依据时分析双边结构性权衡，指出副主编最可能的拒稿杀招，并设计 1 个最小可证伪试验。没读到全文的文献请明确标注，不要用空泛创新打分代替证据判断。
- **English**:
  > Our target problem is `[problem]`, our proposed mechanism is `[mechanism]`, and closest known prior works are `[refs or unknown]`. Identify the sharpest close-neighbor overlap risks, identify the knowledge gap and any evidence-supported trade-off, surface the strongest Associate Editor kill-argument, and propose one minimal falsifiable test before we scale up coding.

### C. Mixed Empirical Results Without Hype or Apologies (`结果混合，不想硬吹全面最优`)
- **中文**：
  > 我已有 `[数据/图表路径]`，在部分工况下简单基线表现持平或更优。请先帮我诊断这是实现/统计口径问题、调参不对称、未进入有效作用域，还是真实的物理/统计权衡；把数学保证（Tier C）、离线诊断量（Tier B）和在线可部署量（Tier A）严格分开。优先重分析现有记录，再提出能区分不同解释的最小对照实验；不要删不利数据，也不要写空洞免责套话。
- **English**:
  > In `[results/plots]`, a simpler baseline ties or wins in part of the regime. Diagnose whether this stems from implementation bugs, tuning asymmetry, operating outside the active regime, or a genuine Pareto trade-off—strictly separating Tier A (online deployable), Tier B (offline diagnostic), and Tier C (theoretical sufficient conditions). Propose a minimal disambiguating check without hiding unfavorable regimes or adding hollow disclaimers.

### D. Line-by-Line Equation–Code–Table Parity Audit (`核对公式、代码与图表数值`)
- **中文**：
  > 请逐项对齐 `[正文方法/定理/算法小节]` 与 `[代码入口及运行记录]`，重点核查维度单位、信息时序（是否误用未来或真值信息）、归一化常数、边界退化处理、数值容差及并列同分选择规则（tie-breaking：区分“存在最优解”与“实际返回解”）。先列出精确差异及哪些影响核心结论，再用独立重算路径核对正文表格数值。本轮 `[仅只读报告 / 允许在候选分支修复]`。
- **English**:
  > Audit `[manuscript sections/equations]` against `[code entrypoints & logs]` line-by-line: check dimensions/units, causal information timing, normalization constants, edge cases, numerical tolerances, and deterministic tie-breaking (existence vs. returned solution). Recompute manuscript table numbers via an independent path from raw trial records.

### E. Designing Minimal Identifiable Ablations (`补实验而不无效堆数据`)
- **中文**：
  > 我们要验证的核心主张是 `[具体主张]`，现有证据是 `[已有结果]`，计算资源上限为 `[资源限制]`。请设计最小可识别的单因素对照/消融阶梯，明确真正的独立实验单位、固定预算、配对种子方式、主要评价指标及证伪判据；区分历史数据重算、离线回放与新运行实验。
- **English**:
  > To test `[claim]` given `[existing evidence]` and compute budget `[budget]`, design a minimal single-factor ablation ladder specifying the true independent experimental unit, paired seed protocol, fixed budgets, primary metric, and falsification threshold.

### F. Editing on an Approved Baseline Without Rewriting From Scratch (`在认可底稿上精修`)
- **中文**：
  > 请严格以 `[底稿路径]` 为唯一基准解决 `[问题清单]`。保留底稿原有的行文结构与自然语感，不推倒重写；删除通不过“句子删除测试”的空泛防御性套话，将必要假设与适用域正向融入具体陈述，并输出“针对问题 → 修改位置 → 全局联动 → 验证结果”的对照说明。
- **English**:
  > Using `[baseline file]` as the sole foundation, resolve `[issue list]` surgically without rewriting unaffected prose. Apply the Sentence Deletion Test to remove defensive filler while baking necessary scope conditions positively into claims, and summarize global cross-section updates.

### G. Co-Designing Figures & Text (`同时改图与行文`)
- **中文**：
  > 请先明确每张图负责回答哪个唯一问题、正文在何处铺垫该问题、图后得出什么结论。在不篡改真实数据的前提下优化 `[图源/脚本]`，渲染编译后的整页 PDF 检查单/双栏实际印刷尺寸下的字号、重叠、色盲/黑白区分度，并确保坐标轴、图注与正文公式符号完全一致。
- **English**:
  > Define each figure's single analytical question, pre-figure setup, and post-figure takeaway. Inspect rendered full-page PDFs at print width for typography, label collisions, grayscale/colorblind legibility, and exact symbol/unit match across text, axes, and captions.

### H. Multi-Round Review Convergence Without Patch-Fragmentation (`多轮审稿防改碎统一收敛`)
- **中文**：
  > 请以干净底稿 `[底稿路径]` 为基准，合并多轮审稿意见 `[意见来源]`。切勿逐轮往正文叠打括号补丁：先去重并按四桶（真硬伤必改 / 有效细节合理分配 / 澄清表达歧义 / 不适用意见有据回应）分级列清决策表，确认后再一次性无痕合入底稿，同步核对摘要、正文、补充材料与 Cover Letter。
- **English**:
  > Reconcile `[all review rounds]` onto clean baseline `[baseline path]` without cumulative patch-fragmentation: deduplicate and classify every item into the 4 Triage Buckets (True Defect / Supporting Detail / Clarify Ambiguity / Evidence-Based Disagreement), then apply approved changes in one cohesive pass.

### I. Rebuilding Clean Native Journal LaTeX & Standalone Zip (`重建并隔离验证 LaTeX 工程`)
- **中文**：
  > 请基于官方模板检查并整理 `[LaTeX 目录]`：不使用未经允许的改行距、改边距或负间距挤版办法；核验引用解析、印出的文献条目及实际引用含义，将 Crossref 元数据筛查与人工核验区分；生成干净的 `LaTeX_source.zip` 并在全新隔离目录解压独立编译、目视核对生成 PDF。
- **English**:
  > Audit `[LaTeX dir]` against the official class and its permitted configuration (avoid unauthorized page squeezing), run `paper_preflight.py` (`audit-latex` + `verify-bib`), build a clean `LaTeX_source.zip`, and verify standalone compilation in an isolated temp folder.

### J. Submission Portal Pre-Flight & Three-Object Parity (`投稿门户交付核对`)
- **中文**：
  > 目标期刊与稿件类型是 `[期刊名 / 类型]`，待交材料在 `[路径]`。请核对官方作者指南与投稿系统实际字段限制（关键词上限、纯文本摘要公式转写、Highlights 字符规则、Cover Letter 单页与称呼、AI/利益冲突/经费声明一致性），并在正式点击提交前比对“本地冻结定稿 vs 门户上传清单 vs 门户下载回来的合成预览 PDF”三者的内容与版本一致，必要的纯文本转写或字段限制有明确记录。最终提交操作由我本人确认。
- **English**:
  > For `[journal & article type]`, audit `[submission folder]` against live author guidelines and portal constraints (keyword caps, plain-text abstract math, Highlights rules, single-page Cover Letter salutation, author-confirmed declarations), and verify content and version parity across local frozen files, portal metadata, and the downloaded portal-built proof PDF, recording necessary plain-text adaptations.

### K. Scoped Single-Item Micro-Edit (`只有一个明确小问题，不启动大流程`)
- **中文**：
  > 本轮只修改 `[某句话 / 某个图注 / 某个表格单元]`，目标是 `[具体要求]`。请保持其余结构和表述不变，只做与该处直接相关的事实与符号一致性核对，不要展开整套选题、综述或全稿重写流程；若顺带发现影响结论的硬伤再单独提醒我。
- **English**:
  > Modify only `[target sentence/caption/cell]` to achieve `[goal]`. Leave all unaffected structure intact and skip full-pipeline ceremony; flag separately only if you spot a genuine factual or mathematical inconsistency.
