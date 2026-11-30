# Module 06 — Companion Skills Matrix & Anti-Clash Guide

`research-paper-conductor` is usable without companion Skills. Its Python scripts use the standard library; external rendering, compilation, lookup, or simulation tools retain their own requirements. However, when paired with specialized open-source research skills, it acts as a **master conductor**—calling each specialist skill only where it adds verifiable value and preventing competing skills from clashing over prose tone or layout.

---

## 1. Recommended Installation Tiers for Fellow Researchers

Students do **not** need to install 20 skills at once. Recommend installing in three practical tiers based on research area:

### Tier 1 — Research, Document, and Prose Options
| Skill Suite | Upstream GitHub Repository | Best Stage & Exact Value Added | Engagement Level |
| :--- | :--- | :--- | :--- |
| **ARIS Research Suite**<br>(`novelty-check`, `kill-argument`, `proof-audit`, `experiment-plan`, `claim-audit`) | `https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep` | **Stages 1, 2, 5**: Editorial stress-test, close-neighbor novelty matrix, quantifier/domain proof auditing, paired single-factor experiment design, and claim–evidence scope checks. | `L1` (Analytical & Audit Lenses) |
| **Academic Research Skills**<br>(`academic-writing`, `academic-review`) | `https://github.com/Imbad0202/academic-research-skills` | **Stages 5 & 6**: Clean LaTeX theorem/algorithm/BibTeX hygiene, Crossref/DOI bibliography verification, and structured point-by-point rebuttal matrices. | `L2` / `L3` (LaTeX & Bib Hygiene) |
| **Anthropic Document Skills**<br>(`pdf`, `docx`) | `https://github.com/anthropics/skills` | **Stages 4 & 6**: Rendering compiled PDFs to high-DPI PNGs for visual layout/collision inspection, plus clean OOXML editing for `Cover_letter.docx`, `Highlights.docx`, and `Abstract.docx`. | `L3` (Document & Visual Tooling) |
| **Humanizer / Academic Voice Polish**<br>(`humanizer`, `academic-humanizer`, `humanizer-zh`) | `https://github.com/blader/humanizer` | **Stage 3 & 5**: Removing stiff AI phrasing, inflated buzzwords, and mechanical transitions in English or Chinese drafts **without** altering numbers, citations, or technical scope. | `L1` (Optional Final Prose Pass) |

---

### Tier 2 — Figures, Schematics & Visual Hierarchy Pack
| Skill Suite | Upstream GitHub Repository | Best Stage & Exact Value Added | Engagement Level |
| :--- | :--- | :--- | :--- |
| **Nature Figure Skill** | `https://github.com/jing1312/nature-figure-skill` | **Stage 4**: Multi-panel density planning, visual hierarchy, panel lettering, and column-width typography standards. | `L2` (Layout Spec) |
| **Nature Skills Suite** | `https://github.com/Yuan1z0825/nature-skills` | **Stages 3, 4, 5**: Concise summary framing, high-impact figure storytelling audit, and calm reviewer-response structure. | `L1` / `L2` (Framing & Figure QA) |
| **Orchestra AI Research Skills**<br>(plotting & rigor reviewer) | `https://github.com/Orchestra-Research/AI-Research-SKILLs` | **Stages 2 & 4**: Publication-grade Matplotlib/PGFPlots/TikZ layout specs and script-to-table/figure provenance auditing. | `L2` / `L3` (Plotting & Rigor) |
| **FigGenie & Paper Redraw** | `https://github.com/Sleepy-Avacado/FigGenie-paper-diagram-skill`<br>`https://github.com/Dichen-Li/research-paper-tools` | **Stage 4**: Editable vector system/method block diagrams (`.svg`/`.pdf`) with orthogonal routing and text-box collision checks. | `L2` / `L3` (Schematics) |

---

### Tier 3 — Deep Quantitative, Critical Thinking & Paragraph Craft Pack (Optional)
| Skill Suite | Upstream GitHub Repository | Best Stage & Exact Value Added | Engagement Level |
| :--- | :--- | :--- | :--- |
| **K-Dense Scientific Agent Skills**<br>(`peer-review`, `scientific-critical-thinking`, `scientific-visualization`, `statistical-analysis`, `sympy`) | `https://github.com/K-Dense-AI/scientific-agent-skills` | **Stages 2, 4, 5**: Detecting hidden confounders/baseline asymmetry, paired nonparametric tests/CIs, SymPy symbolic algebra checks, and Okabe–Ito colorblind-safe encoding. | `L1`–`L3` (Stats, Math & Audit) |
| **SciPilot Writing & Figure Suite** | `https://github.com/Haojae/scipilot-writing-skill`<br>`https://github.com/Haojae/scipilot-figure-skill` | **Stages 3, 4, 6**: Section-level writing lint (`writing_lint.py`), visualization pitfall checks (`viz_pitfalls`), and visual QA gates. | `L0` / `L3` (Linting) |
| **Wenyu Academic Writing & Literature Hub** | `https://github.com/WenyuChiou/academic-writing-skills`<br>`https://github.com/WenyuChiou/research-hub` | **Stages 1 & 3**: Topic-sentence progression, cross-paragraph argument contracts, and assumption-based related-work synthesis matrices. | `L1` (Paragraph & Lit Flow) |
| **Nobel First-Principles Falsifier** | `https://github.com/limi124/nobel-skill` | **Stage 1**: Counter-packaging devil's advocate—strips buzzwords and tests whether every module is structurally necessary. | `L0` / `L1` (Idea Stress-Test) |

---

## 2. Anti-Clash Harmonization Rules (How Conductor Coordinates Companion Skills)

When two or more companion skills are installed, use these harmonization principles so they amplify rather than sabotage each other:

1. **Never Inherit Rigid Questionnaires or Full Pipelines**: Many standalone skills contain mandatory 5-step intake locks or fixed multi-agent loops. Under `research-paper-conductor`, extract **only the relevant analytical checklist or script (`L0`–`L3`)** needed for the current task.
2. **Reconcile Venue Genre Upfront (No "Nature Tone in a Math Letter")**:
   - If writing a concise mathematical/engineering Letter (`IEEE`, `Elsevier`, `SIAM`), take **visual clarity and panel alignment** from `nature-figure-skill` (`L2`), **NOT** sweeping popular-science opening hooks—keep prose formal, theorem-anchored, and assumption-explicit.
   - Conversely, if writing an interdisciplinary `Nature Communications` / `Science Advances` article, foreground broad scientific significance in Page 1 and place dense proof machinery in Methods / Supplementary Information.
3. **Humanizer Improves Expression, Not Evidence**: Prose voice skills (`humanizer`, `academic-humanizer`, `humanizer-zh`) can support relevant drafting or revision passages. Every number, citation `[k]`, quantifier, inequality sign, and scope qualifier must retain its meaning unless a separately justified technical correction is approved (inspect the diff and the rendered result).
4. **Single Writer Per Output File**: Never let two plotting scripts or two LaTeX formatters overwrite the same file sequentially with competing style preambles. Merge the agreed palette/font/width specification once, then generate cleanly through one unified script.
5. **Upstream Provenance & License Respect**: Companion skills linked above remain independent upstream projects governed by their respective repository licenses. Reference or install them from their official sources rather than copying third-party skill files into redistributable packages without verifying license terms.

Companion names are capability hints, not a claim that every alias ships in the linked repository. For example, the linked Humanizer repository is distinct from locally named academic or Chinese adaptations. Confirm declared names and licenses before use.
