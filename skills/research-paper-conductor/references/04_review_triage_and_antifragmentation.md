# Module 04 — Adversarial Review Triage & Anti-Fragmentation Convergence

Use this module when running pre-submission simulated peer reviews (across multiple AI models or lab mates), reconciling advisor + co-author edits, or responding to official journal/conference referee reports.

> Examples, counts, and section patterns here are illustrative. Adapt them to the research question, evidence, and current venue rules; they are not project results or mandatory quotas.

---

## 1. Why Multi-Round Iterative Patching Ruins Good Papers

A classic trap in AI-assisted paper revision is **cumulative patch-fragmentation**:
1. You start from a clean, readable manuscript (`Baseline V0`).
2. Reviewer/Agent Round 1 raises 8 edge-case questions $\to$ you insert 8 parenthetical caveats into the Abstract, Introduction, and Remarks.
3. Round 2 complains the caveats sound convoluted and asks 6 new sub-questions $\to$ you bolt on 6 more clauses and two extra footnotes.
4. By Round 5 (`Rolled Version A`), every paragraph is overloaded with defensive qualifiers (`"(though under finite-horizon idealized assumptions and offline evaluation...)"`), page length overflows, and the paper's natural rhythm and primary contribution are buried!

**Golden Rule**: **Diverge aggressively to *discover* critiques; converge *once* on a clean baseline to *edit*.**

---

## 2. Step 1: Structured Adversarial Pre-Review (Finding Real Flaws)

Before submitting—or before finalizing a major revision—use independent editorial and specialist perspectives when useful (a fresh context can reduce, but does not eliminate, shared bias) checking:
1. **Fatal Mathematical / Algorithmic Gaps**: Quantifier swaps (`\forall` vs. `\exists`), hidden division-by-zero or non-compactness edge cases, unstated causal delays, or mismatch between Theorem assumptions and simulation setup.
2. **Code–Manuscript Discrepancies**: Any constant, normalization, tie-breaker, or sample exclusion in code that contradicts the text.
3. **Baseline & Statistical Fairness**: Missing within-architecture control, asymmetric hyperparameter tuning, or mean-only reporting on skewed distributions.
4. **Venue Genre & Scope Fit**: Overstated Abstract/Title claims relative to actual evidence, or missing foundational citations.

---

## 3. Step 2: The 4-Bucket Critique Triage Matrix

**Never apply reviewer suggestions blindly.** Human and AI reviewers can identify real defects or propose unsupported scope changes. Judge each comment by evidence and its effect on the claim, not by reviewer identity or a presumed acceptance ratio.

Collect **all** comments from all review rounds into `internal_qa/review_triage_matrix.md` and assign every item to **one of four buckets** *before touching the manuscript*:

| Bucket | Criteria | Action Policy |
| :--- | :--- | :--- |
| **Bucket 1 — True Hard Defect (`真硬伤：正文必改`)** | Factual/math error, quantifier omission, code–equation mismatch, broken citation, missing essential control, or genuine ambiguity that causes false inference. | Fix cleanly at the structural root in Main Text (and code/tables if needed), preserving surrounding sentence flow. |
| **Bucket 2 — Valid Technical Detail (`细节刺：顺带入补充材料`)** | Secondary edge-case onset step, tie-breaking rule, auxiliary hyperparameter sensitivity, or extended proof step that adds rigor for specialists but clogs the main narrative. | Keep Main Text lean; add the explanation or diagnostic evidence needed in `Supplementary_material.tex` (`Sec. Sx`). |
| **Bucket 3 — Preventable Misreading (`防误读：正文一词点睛`)** | Reviewer misread a diagnostic metric as an online input, or misread a local bound as global—not because the math is wrong, but because one noun/adjective was slightly loose. | Clarify the first definition or affected reasoning; use a short terminology edit when sufficient (e.g., change `"adaptive weight"` $\to$ `"causal runtime weight"`, or `"error bound"` $\to$ `"finite-horizon error bound"`). |
| **Bucket 4 — Out-of-Scope / Defensive Bloat (`伪刺或扩写诱惑：坚决不改`)** | Demands that turn an 8-page Letter into a 25-page survey, ask to repeat caveats in the Abstract that are already clear in Section 2, or push anxious self-deprecation. | **Leave Main Text untouched.** Record a polite, evidence-backed rationale in `internal_qa/` (or the formal Rebuttal Letter) explaining why the current scope is intentional. |

---

## 4. Step 3: Clean-Baseline One-Shot Synthesis (`干净底稿一次性合成法`)

When accumulated edits have fragmented the manuscript, or when you have an advisor-approved clean draft (`V_clean`) plus a multi-round patched draft (`V_rolled`):

1. **Diff `V_rolled` against `V_clean`** paragraph by paragraph.
2. **Audit Every Diff Item** through the 4-Bucket Matrix:
   - Keep **100% of Bucket 1** mathematical/factual fixes, citation corrections, and verified table numbers.
   - Compress verbose caveats into **Bucket 3** 1–3 word precision edits, or relocate heavy implementation minutiae to **Bucket 2** (Supplement).
   - Strip out **100% of Bucket 4** defensive filler and repetitive throat-clearing.
3. **Apply the Approved Delta Directly onto `V_clean` in One Cohesive Pass (`V_final`)**:
   - Read the resulting paragraphs aloud from start to finish: every edit must sound as if the original human author wrote it naturally on day one, with zero "stitch marks".
4. *(Optional High-Stakes Verification)*: Send `V_rolled` and `V_final` side-by-side to a fresh, memory-free referee prompt using the target publisher's structured peer-review rubric (e.g., Elsevier / IEEE / NeurIPS review form) to confirm `V_final` retains full technical rigor with superior readability.

---

## 5. Official Peer-Review Rebuttal Protocol (R&R Stage)

When writing a formal `Response_to_Reviewers`:
1. **Brief Executive Summary**: Summarize the consequential improvements (new paired experiment, sharpened theorem scope, clarified notation) so the Associate Editor sees decisive progress immediately.
2. ** Self-Contained Point-by-Point Blocks**:
   - Quote or faithfully summarize `Reviewer #X, Comment Y`.
   - Start with a **direct answer in the first sentence** (what was changed, what new experiment shows, or why the assumption holds)—skip sycophantic flattery (*"Thank you for this extraordinarily brilliant comment"* $\to$ use calm, respectful scholarly courtesy: *"We thank the reviewer for pointing out..."*).
   - Paste or quote the **exact revised manuscript excerpt / equation / compact table** right inside the response letter with exact page/line/section pointers (`Section 3.2, p. 5, lines 14–19`), so the referee never has to hunt back and forth.

---

## 6. Practical Prompt Recipes for Researchers (Stage 5)

- *"Act as an Associate Editor and two skeptical referees for `<Journal>`. Without flattering us, list all potential kill-arguments, mathematical scope leaks, and code–paper mismatches in our current draft."*
- *"We have accumulated 4 rounds of review edits (`draft_v4.tex`) starting from our clean baseline (`draft_v1_clean.tex`). Run the `research-paper-conductor` 4-Bucket Critique Triage across every diff, tell me what to keep in main text, which explanations belong in the Supplement, which ambiguities need clarification, and which suggestions lack support—then synthesize a clean `Version B` directly on `draft_v1_clean.tex`."*

**Companion Skills to Pull In (If Installed)**:
- `aris-kill-argument` & `aris-claim-audit` (`L1` AE rejection memo & section-by-section scope alignment)
- `aris-proof-audit` (`L1` quantifier/domain/index proof check)
- `imbad-academic-review` & `kdense-peer-review` (`L1`/`L2` structured peer-review rubric & point-by-point response matrix)
- `nature-skill-suite` (`L1` concise reviewer-response framing)
