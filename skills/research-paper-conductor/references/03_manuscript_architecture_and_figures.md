# Module 03 — Manuscript Architecture, Prose Craft & Figure–Supplement Co-Design

Use this module when outlining or drafting a manuscript from scratch, restructuring a sluggish Introduction, designing/auditing figures and captions, or splitting dense technical material cleanly between Main Text and Supplementary Material.

> Examples, counts, and section patterns here are illustrative. Adapt them to the research question, evidence, and current venue rules; they are not project results or mandatory quotas.

---

## 1. Early Reader Orientation (The Front-Pages Funnel, Adapted by Genre)

Opening pages orient the reader. Across short communications, conference papers, and full articles, ensure the opening pages establish **what the problem is, why prior methods fall short, what concrete increment is achieved, and what evidence supports it**—adapting pacing to the venue's genre rather than forcing every article type into identical paragraph counts:

1. **Title (Discoverable + Scope-Honest)**
   - Name the **specific problem regime + core mechanism + guaranteed/achieved property**. Avoid empty hype words (*"Novel", "Revolutionary", "Universal", "Ultra-Fast"*) and vague generic labels (*"An Improved Method for..."*).
2. **Abstract (use the venue word limit; these are rhetorical moves, not required paragraphs)**
   - **Move 1 (1–2 sentences)**: Concrete problem context and the exact structural bottleneck of existing approaches.
   - **Move 2 (1–2 sentences)**: Core mechanism introduced and *how* it resolves the tension (specify key operating scope, e.g., online/causal, sample-bounded, model-agnostic).
   - **Move 3 (1–2 sentences)**: Sharpest theoretical guarantee (under stated class of conditions) + primary quantitative gain from paired experiments.
   - **Move 4 (0.5–1 sentence, optional/venue-dependent)**: Operating envelope or practical implication.
3. **Introduction (adapt these paragraph functions to the argument)**
   - **P1 — Stakes & Operational Setting**: Define the concrete task and why the regime of interest matters.
   - **P2 — Literature Clustered by Technical Assumption & Failure Boundary**: Group prior works by *mechanism family and structural limitation*—never as a chronological laundry list (`"Ref [1] did X. Ref [2] did Y."`).
   - **P3 — The Core Structural Tension (The Pivot)**: Pinpoint the exact trade-off or unobservable gap that leaves the problem open.
   - **P4 — Our Key Mechanism Insight**: Explain the intuition of your solution in 4–6 crisp sentences *before* listing contributions, foreshadowing the main sections/theorems.
   - **P5 — Ranked, Falsifiable Contributions (2–4 Bullets)**: Order strictly from highest scientific weight to supporting validation. Each bullet must state **what is built/proved $\to$ why it is non-trivial $\to$ exact pointer (`Section 3 / Theorem 2 / Fig. 2`)**.
4. **Cross-Section Foreshadowing & Callbacks (`前后呼应`)**
   - Every tension raised in the Introduction must receive an explicit callback when resolved in the Theory (`Remark 2`) and Empirical Results (`Section 4.2`). Never introduce an orphan motivation that vanishes after Section 1, or an unmotivated lemma in Section 3.

---

## 2. Scholarly Prose Craft: Positive Precision vs. Defensive Fluff

AI-generated academic prose suffers from two opposite diseases: **inflated marketing slop** (*"pivotal", "seamlessly", "underscores", "paradigm shift"*) and **anxious defensive disclaimers** (*"It is worth noting that our study does not claim to solve all cases and is merely an initial step..."*).

Apply these prose checks:
1. **Delete Purely Defensive Reassurance**: Never write sentences whose only job is apologizing. Instead, bake exact assumptions and comparison domains **positively** into the claim itself:
   - *Weak/Defensive*: `"Our estimator achieves superior performance. However, we do not claim it beats oracle methods when noise is zero."`
   - *Strong/Precise*: `"Across moderate-to-high observation noise ($\sigma \ge 0.1$), the estimator reduces paired RMSE by 18%–34% relative to causal baselines while matching standard least-squares in the low-noise limit ($\sigma \to 0$)."`
   - **The Sentence Deletion Test (`句子删除测试`)**: Ask of every sentence: *"If I delete this sentence, do we lose a logical step, necessary condition, source citation, empirical fact, setup, or callback?"* If none of those are lost—leaving only "sounding cautious" or "sounding important"—delete it. Place genuine limitations once where they affect inference rather than repeating generic caveats at the end of every section.
2. **Topic-Sentence Progression**: A reader skimming **only the first sentence of every paragraph** in a section should still follow the main argumentative thread.
3. **Theorem–Remark–Proof Rhythm (For Theoretical Papers)**:
   - *Before Theorem*: 1–2 sentences explaining what physical/algorithmic property the theorem establishes.
   - *Inside Theorem*: Self-contained assumptions, quantifier order (`For any ... there exists ...`), and explicit constants/rates.
   - *Proof Sketch / Full Proof*: Highlight the key non-standard inequality or structural step in the main text; move routine algebraic expansions to the Appendix/Supplement if space is tight.
   - *After Theorem (1 Focused Remark)*: Interpret conservatism, edge cases ($T \to \infty$ or $\epsilon \to 0$), or how assumptions compare with prior theorems—never stack 5 rambling remarks in a row.
4. **Zero Internal Workflow Leakage**: Never leave phrases like `"audit gate"`, `"checksum verified"`, `"round-3 fix"`, `"baseline freeze"`, or internal version tags inside manuscript or supplement text.

---

## 3. Figure–Text Mutual Reinforcement & Supplement Co-Design

1. **One Analytical Job Per Figure**
   - **Mechanism / Regime Schematic (`Fig. 1`)**: Visualizes signal flow, causal vs. oracle boundaries, or structural trade-off geometry so the reader grasps the core idea before diving into dense algebra.
   - **Primary Paired Performance & Ablation (`Fig. 2`)**: Shows trajectories/distributions + uncertainty bands across paired trials.
   - **Sensitivity / Crossover Diagnostic (`Fig. 3`)**: Maps the operating envelope across governing parameters, marking theoretical bounds or onset thresholds directly on the plot.
2. **Self-Contained Analytical Captions**
   - A caption should state: **(a) what experiment/regime is plotted**, **(b) aggregation & uncertainty convention** (e.g., *"mean and shaded interquartile range across 50 paired seeds"*), and **(c) the single key visual takeaway** (*"Note the variance collapse for $k \ge 40$ once condition (12) is satisfied"*).
3. **Visual QA at Print Scale**
   - Export vector `.pdf`/`.eps` for LaTeX inclusion, render compiled manuscript pages to `.png`, and check at the actual column width specified by the venue:
     - Smallest tick/legend text remains legible at print scale and meets venue requirements;
     - Okabe–Ito or Viridis colorblind-safe palette **plus** distinct line styles (`solid`, `dashed`, `dotted`, markers) so grayscale printing remains unambiguous;
     - Zero legend-curve overlaps, clipped axes, or inconsistent variable fonts ($E_k$ italicized in math vs. upright `Ek` in plot).
4. **Purposeful Companion Supplement (length follows the supporting content)**
   - Keep the Supplement crisp, cross-referenced (`Section S1`, `Lemma S1`, `Table S1`, `Fig. S1`), and strictly focused on supporting proofs, full hyperparameter/tie-breaker reproducibility tables, and secondary ablations—never use the Supplement as a dumping ground for rough notes.

---

## 4. Practical Prompt Recipes for Researchers (Stage 3 & 4)

- *"Use `research-paper-conductor` to design a venue-appropriate opening argument (Title options, Abstract, and Introduction functions with ranked contributions) anchored to `GOAL.md`."*
- *"Render all pages of `Manuscript.pdf` and `Supplementary_material.pdf` to PNGs and perform a cold visual + notation parity audit across every figure, caption, table, and referenced equation."*

**Companion Skills to Pull In (If Installed)**:
- `wenyu-academic-writing` (`L1` cross-paragraph argument contracts & transition diagnostics)
- `academic-humanizer` (English) / `humanizer-zh` (Chinese) (`L1` natural scholarly voice polish—strictly preserving all numbers, equations, and scope limits)
- `nature-figure-jing1312`, `nature-skill-suite`, `orchestra-academic-plotting`, `kdense-scientific-visualization`, `figgenie-and-redraw` (`L2` panel composition, Okabe–Ito encoding, and vector schematics)
