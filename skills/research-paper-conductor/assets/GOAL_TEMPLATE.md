# GOAL.md — Living Research & Manuscript Charter

> Keep this charter concise. Update it whenever experimental findings, mathematical scope, or reviewer/co-author feedback sharpens the project's direction. Preserve verified facts and current user requirements; reassess provisional choices when evidence changes.

## 1. North-Star Objective (`总目标`)
- **Target Venue & Format**: `<Target venue, article type, and verified format limits>`
- **Core Problem & Failure Boundary of Prior Art**: `<In 2 sentences: what specific structural regime breaks existing baselines and why?>`
- **Core Mechanism & Structural Tension Resolved**: `<In 2 sentences: what mechanism do we introduce, what trade-off tension does it navigate, and what honest operating boundary remains?>`
- **Primary Reader Takeaway**: `<What single crisp insight + verified result should an Associate Editor remember after a 4-minute skim?>`

## 2. Three-Tier Scope & Claim Contract (`主张与可观测性边界`)
- **Tier A — Online / Runtime Deployable Quantities**: `<Inputs/statistics strictly available to the algorithm during deployment>`
- **Tier B — Offline / Oracle Diagnostic Quantities**: `<Ground-truth metrics used strictly for post-hoc evaluation or explanatory validation>`
- **Tier C — Theoretical Sufficient Conditions vs. Empirical Stress Regime**: `<Exact assumptions used in proofs vs. broader regimes tested numerically>`

## 3. Clarified Design Consensus (`演进共识`)
- **Contribution Hierarchy (Ordered by Scientific Weight)**:
  1. `<Primary Mechanism / Theoretical Guarantee>`
  2. `<Identifiable Causal Gain / Algorithmic Property>`
  3. `<Empirical Validation & Boundary Characterization>`
- **Main Text vs. Supplement Split**:
  - *Main Text*: `<Core formulation, main theorem/proof sketch, primary architecture/mechanism figure, paired causal benchmark, key boundary diagnostic>`
  - *Supplementary Material*: `<Full technical lemmas, secondary hyperparameter sweeps, tie-breaking implementation details, extended seed tables>`
- **Visual & Prose Standards**:
  - Use the official venue template with its permitted settings.
  - Consistent notation across code, equations, tables, figure axes, and captions.
  - Positive, scope-precise prose (zero hollow defensive disclaimers; zero leaked `internal_qa/` jargon).

## 4. Anti-Regression Red Lines (`纠偏不回退红线`)
### Facts and Constraints (Mark Each as Verified or Pending)
- [ ] `<e.g., Baseline B must use the exact same parameter budget / pre-specified trial set as Proposed Method>`
- [ ] `<e.g., Theorem 2 holds under Assumption A2 (uniformly bounded noise), NOT unbounded heavy-tailed noise>`
- [ ] `<e.g., Exclude corrupted calibration run X per data provenance audit>`

### Stylistic & Editorial Guardrails (Confirmed Preferences)
- [ ] `<e.g., Keep Abstract <= 180 words and single-paragraph>`
- [ ] `<e.g., Address Cover Letter to "Dear Editors at <Journal>," unless a specific handling editor is confirmed>`
- [ ] `<e.g., Preserve author-approved AI-assistance and funding declarations verbatim>`

## 5. Authority and Next Action
- **Authoritative inputs and execution environment**: `<Current draft, data/code entries, dependencies, and reproducible commands>`
- **Next useful result and decision criterion**: `<Concrete deliverable, unresolved inference, and sufficient acceptance evidence>`
