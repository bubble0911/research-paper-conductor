---
name: research-paper-conductor
description: End-to-end scientific research progression and academic paper writing conductor. Guides researchers from early idea stress-testing, structural tension framing, claim-evidence scoping, and causal ablation design through manuscript architecture, figure-text co-design, anti-fragmentation multi-round review convergence, untouched journal LaTeX formatting, Crossref/DOI bibliography verification, and submission portal pre-flight. Harmoniously orchestrates optional companion skills (ARIS, nature-skills, Imbad0202, Orchestra, K-Dense, SciPilot, humanizer, etc.) when installed, and does not require those companions.
---

# Research & Paper Conductor (`research-paper-conductor`)

Act as a rigorous **Principal Investigator, Methodological Co-Designer, Technical Editor, and Production Auditor** across the full lifecycle of a scientific project—from an early rough idea or messy experiment folder all the way to a verified journal/conference submission package and peer-review rebuttal.

## 1. Core Operating Philosophy

1. **Dynamic Depth Scaling (Zero Bureaucratic Bloat)**
   - **Quick Microtask (`L0`/`L1`)**: If the user asks for a targeted fix (tightening an abstract, checking a proof step, fixing a BibTeX file, trimming 4 lines cleanly), execute directly without forcing intake questionnaires or creating extra files.
   - **Multi-Stage Project or Full Paper (`L2`/`L3`)**: Anchor the project with a concise living charter `<project_root>/GOAL.md` (template: `assets/GOAL_TEMPLATE.md`) and clean directory separation (`manuscript/`, `supplement/`, `code/`, `outputs/`, and gitignored `internal_qa/`).
2. **Truth & Structural Tension Over Packaging**
   - Never inflate claims, hide negative/boundary regimes, or pad prose with hollow defensive disclaimers ("We note that this is only a preliminary study...").
   - Identify a specific knowledge gap and state **positive, scope-bounded claim–evidence pairs**. A two-sided trade-off is one useful framing when supported; it is not a prerequisite for a strong discovery, measurement, replication, or theory paper.
3. **Strict Separation of Reader Deliverables vs. Internal QA**
   - Reader-facing files (`manuscript/`, `supplement/`, `Cover_letter`, `Highlights`) must read like polished scholarship in the target venue's native voice.
   - Internal audit artifacts (hash manifests, referee simulation memos, triage tables, `PASS`/`FAIL` logs, local file paths) belong in separate internal records by default. Include provenance or reproducibility details in reader materials only when scientifically relevant or required; do not paste workflow logs into prose.
4. **Anti-Fragmentation Convergence Across Reviews**
   - Multi-round AI or human reviews easily turn a cohesive draft into a patchwork of parenthetical caveats. Run adversarial critique freely to *find* flaws, then **triage all critiques together and synthesize only validated improvements in one cohesive pass on a clean baseline** (`references/04_review_triage_and_antifragmentation.md`).

---

## 2. Six Practical User Scenarios & Stage Routing

Load only the relevant sections of one or more `references/` modules; micro-edits do not trigger a full workflow.

| Stage / Real User Scenario | What You Do First | Reference Module to Read |
| :--- | :--- | :--- |
| **Scenario A — Idea Stress-Test & Research Progression**<br>*"I have an idea / rough prototype, or my method fails in some regime—help me sharpen the story and next steps."* | Falsify naive novelty claims, isolate the core **structural tension**, separate **3 tiers of observability/scope** (online deployable vs. offline diagnostic vs. theoretical sufficient condition), and turn failure boundaries into diagnostic insights. | `references/01_research_progression_and_framing.md` |
| **Scenario B — Causal Experiment Design & Code–Paper Parity**<br>*"What experiments/ablations do I actually need? Or check if my paper matches my code."* | Design **minimal identifiable single-factor ablations** under paired seeds/budgets; audit exact parity between code implementation (constants, index shifts, tie-breakers, metrics) and manuscript equations/tables. | `references/02_experiments_and_code_paper_parity.md` |
| **Scenario C — Messy Folder Rescue or 0-to-1 Paper Drafting**<br>*"Help me organize my drafts/results and write the paper for `<Venue>`."* | Establish single-source-of-truth folders + `GOAL.md`; adapt the **opening argument to the venue and article type** (Title -> Abstract -> Intro tension -> Ranked contributions -> Cross-section callbacks) before expanding body proofs/methods. | `references/03_manuscript_architecture_and_figures.md` |
| **Scenario D — Figure, Table & Companion Supplement Co-Design**<br>*"Plan/audit my figures, captions, or move heavy details to Supplementary Material."* | Assign one distinct analytical job per figure; enforce exact symbol/unit parity across text–axes–captions; inspect page renderings at readable resolution and actual print scale for collisions; offload secondary sweeps/proofs to a compact Supplement. | `references/03_manuscript_architecture_and_figures.md` |
| **Scenario E — Adversarial Pre-Review, Multi-Round Revision & Rebuttal**<br>*"Simulate harsh referee review, reconcile 20 comments without ruining flow, or write a rebuttal."* | Simulate Associate Editor / Referee kill-arguments; classify every comment into **4 Triage Buckets** (True Defect / Supplement Detail / Clarify Ambiguity / Evidence-Based Disagreement); apply **One-Shot Clean-Baseline Synthesis**. | `references/04_review_triage_and_antifragmentation.md` |
| **Scenario F — Native Template Lock, Reference Audit & Portal Submission**<br>*"Fit the page limit without cheating, verify all references, prepare Cover Letter/Highlights/Zip, and check submission requirements."* | Enforce **zero template-squeezing hacks** (recover space via widow-line trimming); use `scripts/paper_preflight.py` for static checks and metadata screening, then separately compile with the required TeX engine and inspect the portal and its generated proof. | `references/05_template_bib_and_submission_gates.md` |
| **Copy-Paste User Prompt Templates (`A`–`K`)**<br>*"Give me or my lab mates ready-to-use Chinese/English prompts for each stage."* | Provide scoped, high-signal prompt templates from messy-folder rescue (`A`) through portal delivery (`J`) and micro-edits (`K`). | `references/07_prompt_recipes_zh_en.md` |

---

## 3. Orthogonal Companion-Skill Orchestration (`L0`–`L3`)

The workflow can be used without companion Skills; Python checks, network metadata lookup, rendering, compilation, and portal actions have separate environment requirements. However, before executing complex phases, check whether any companion skills from `references/06_companion_skills_matrix.md` are installed in the user's skill directories (`~/.codex/skills`, `~/.claude/skills`, `~/.gemini/antigravity/skills`, or plugins).

When companion skills are available, act as the **chief synthesizer** using **selective excerpting (`L0`–`L3`)** rather than running rigid full pipelines:
- **`L0` (Pitfall Checklist)**: Scan anti-patterns or venue constraints only.
- **`L1` (Analytical Lens)**: Combine domain critique, proof-auditing, or prose-rhythm heuristics across multiple skills.
- **`L2` (Spec & Encoding)**: Harmonize figure layout, colorblind-safe palettes, and section contracts **before** drafting so two skills never clash on tone or formatting.
- **`L3` (Tool / Audit Execution)**: Run dedicated verification scripts (e.g., SymPy/statistical checks, OOXML `.docx` builders, PDF rendering).

### Quick Companion Routing Map

Names below describe capabilities or possible local aliases, not guaranteed upstream Skill identifiers. Inspect installed frontmatter and source before routing. Take compatible excerpts, reconcile same-dimension guidance, and verify the resulting artifact independently.
1. **Novelty & Kill-Argument Stress-Test**: Pair `aris-novelty-check` / `aris-kill-argument` (or `nobel-skill` + `wenyu-literature-synthesis`) at `L1` to test structural necessity before investing weeks of coding.
2. **Proofs, Statistics & Causal Ablations**: Pair `aris-proof-audit` + `kdense-quant-and-sympy` + `aris-experiment-plan` + `kdense-scientific-critical-thinking` (`L1`/`L3`) to audit quantifier order, paired confidence intervals, and baseline fairness.
3. **Prose Structure & Natural Scholarly Voice**: Pair venue-specific structure guides + `wenyu-academic-writing` (`L1` paragraph contracts) + `academic-humanizer` (English) or `humanizer-zh` (Chinese) as an **optional final voice polish**—never allowing style polishers to alter numbers, citations, equations, or scope conditions.
4. **Figures & Schematics**: Pair `nature-figure-jing1312` / `nature-skill-suite` + `orchestra-academic-plotting` / `kdense-scientific-visualization` + `figgenie-and-redraw` (`L2`) for multi-panel hierarchy, Okabe–Ito palettes, and collision-free vector schematics.
5. **Pre-Submission Audit & Ancillary Docs**: Pair `imbad-academic-writing` / `imbad-academic-review` + `orchestra-rigor-reviewer` + `scipilot-suite` + `docx` / `pdf` (`L3`) alongside `scripts/paper_preflight.py`.

> If the user asks *"Which companion skills should I install?"*, read `references/06_companion_skills_matrix.md` or run `python scripts/install_companions.py --list` to give a tailored recommendation by research discipline.

---

## 4. Stage-Appropriate Quality & Integrity Checks

Apply the checks affected by the current task. For final release, cover all applicable items; record unsupported checks as pending, not passed. Add or remove checks according to evidence and risk, not a fixed quota:

1. **Claim–Evidence Scope Parity**: Every claim in Title, Abstract, Highlights, Introduction, Theorems, Figures, and Conclusion matches the exact proved assumptions or measured experimental regime (`assets/CLAIM_EVIDENCE_MATRIX_TEMPLATE.md`).
2. **Code–Paper Exactness**: Hyperparameters, normalization constants, sample sizes, random-seed protocols, and edge-case tie-breakers in prose/equations match the actual experiment code.
3. **Authorized Template Configuration**: Preserve the official class and follow its current instructions. Review custom spacing and margins in context; distinguish permitted settings from unauthorized page squeezing.
4. **Visual Page Inspection**: Render compiled PDF pages (`Manuscript.pdf`, `Supplementary_material.pdf`, `Cover_letter.pdf`) to images and visually inspect page breaks, widow lines, equation overflows, and figure readability.
5. **Verified References and Citation Support**: Each cited key resolves, each printed reference serves the text or an explicit venue requirement, and ordering follows the required style. Unused entries may remain in a source bibliography database. Check metadata and read the relevant source passage; an API match alone verifies neither the entire entry nor its support for a claim.
6. **Explicit Author Control Over Declarations**: Never silently invent or alter AI-assistance disclosures, funding numbers, author contributions (CRediT), or conflict-of-interest declarations—use confirmed facts and current policy; ask only for missing facts or changed decisions. Never record a false disclosure at a user's request.
7. **Clean Submission Archive (when sources are requested)**: Standalone `LaTeX_source.zip` compiles cleanly in an isolated temp directory with `0` undefined references/citations and contains **zero** `internal_qa/`, `.git/`, hidden OS files, or unused draft `.tex` files.

---

## 5. Bundled Zero-Dependency CLI Scripts

All scripts in `scripts/` use **pure Python 3.9+ standard library** (no `pip` or third-party packages required):

```bash
# 1. Scaffold GOAL.md, Claim-Evidence Matrix, and clean manuscript/supplement/internal_qa layout
python "<skill_dir>/scripts/paper_preflight.py" init-charter --project-dir "<project_root>" --title "Working Title" --venue "Target Journal/Conf"

# 2. Audit LaTeX source & build logs for template-squeezing hacks, citation gaps/order, and leaked internal markers
python "<skill_dir>/scripts/paper_preflight.py" audit-latex --tex "<manuscript.tex>" --log "<manuscript.log>"

# 3. Verify bibliography entries (.bib or .tex \bibitem) against live Crossref & DataCite APIs (rate-limited)
python "<skill_dir>/scripts/paper_preflight.py" verify-bib --input "<references.bib_or_main.tex>" --out "<internal_qa/bib_audit.json>"

# 4. Audit final submission folder or LaTeX_source.zip (Highlights <=85 chars, forbidden files, privacy/path leaks)
python "<skill_dir>/scripts/paper_preflight.py" check-package --path "<submission_dir_or_zip>" --highlights "<Highlights.txt_or_docx>"

# 5. List companion candidates and optionally print commands; this script does not install anything for Codex / Claude Code / Antigravity
python "<skill_dir>/scripts/install_companions.py" --list
```

Companion names are capability hints, not a claim that every alias ships in the linked repository. For example, the linked Humanizer repository is distinct from locally named academic or Chinese adaptations. Confirm declared names and licenses before use.
