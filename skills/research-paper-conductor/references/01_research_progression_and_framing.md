# Module 01 — Research Progression, Idea Stress-Testing & Claim Scoping

Use this module when a researcher is at the **early-to-mid stage of a project**: brainstorming a paper angle, diagnosing why an initial prototype only works in part of the parameter space, auditing whether a contribution is genuinely novel, or deciding whether a work belongs in a concise Letter vs. a full-length Article.

> Examples, counts, and section patterns here are illustrative. Adapt them to the research question, evidence, and current venue rules; they are not project results or mandatory quotas.

---

## 1. From "A + B Packaging" to Genuine Structural Tension

Combining established tools does not by itself establish novelty in (*"Prior work did A; other work did B; we combine A + B on Problem C"*). When the contribution is unclear, use these questions to test it:

1. **What breaks when you do the naive baseline?**
   - If applying standard Method A with tuned hyperparameters already solves Problem C within statistical noise, a performance-superiority claim is unsupported. Investigate whether there is a useful new explanation, guarantee, measurement, replication, or unresolved regime (e.g., ill-conditioned Jacobian, non-stationary drift, communication quantization, small-sample overfitting).
2. **What is the core Structural Tension?**
   - If the evidence supports a trade-off, formulate it as a **coupled two-sided tension** where pushing a single knob helps one term while hurting another:
     - *Generic Example (Signal Estimation)*: Widening an averaging window suppresses high-frequency measurement noise but inflates lag error during abrupt state jumps (lag penalty).
     - *Generic Example (Machine Learning)*: Aggressive token pruning cuts quadratic attention FLOPs (latency benefit) but collapses rare long-range dependency recall on multi-hop inputs (tail-risk penalty).
   - State clearly **why your proposed mechanism alters the Pareto frontier or switches/regularizes across that tension**, rather than merely picking one point on the old curve.
3. **Minimal Removal Falsification Test**
   - Ask: *"If I delete Component M from our proposed method and keep everything else identical, which exact theorem step breaks OR which exact experimental curve degrades?"*
   - A module may instead serve safety, implementation, or reproducibility. Establish its role; remove unjustified complexity, and do not present routine infrastructure as a core contribution.

---

## 2. Three-Tier Observability & Scope Separation

One of the deadliest referee kill-arguments is **oracle leakage** or **scope conflation**—mixing up quantities the deployed algorithm can actually compute online with hindsight diagnostics that require ground truth.

Classify every variable, threshold, and metric in the project by three roles. These are not mutually exclusive: an observable quantity may also occur in a theoretical condition. Record both its availability and its evidential role:

| Tier | Definition | Allowed Role in Paper | Forbidden Misuse |
| :--- | :--- | :--- | :--- |
| **Tier A — Online / Deployable** | Computed strictly from causal runtime observations, known design parameters, and past states. | Algorithm update rules, online stopping/switching gates, adaptive step sizes. | Claiming zero tuning if an unstated hyperparameter was grid-searched on the test seed. |
| **Tier B — Offline / Oracle Diagnostic** | Uses ground-truth parameters, full-horizon hindsight, or Monte Carlo ensemble statistics unavailable at runtime. | Explaining *why* the mechanism works, plotting regime phase diagrams, validating theoretical bounds post-hoc. | Feeding a Tier B quantity into an online decision rule while calling the method "model-free / fully online". |
| **Tier C — Theoretical Sufficient Condition** | Analytical assumptions (`Assumption 1–3`, quantifier order `\forall` vs. `\exists`, Lipschitz/coercivity bounds) needed to prove a theorem. | Formal Theorem/Proposition statements and Remarks on conservatism. | Stating in Abstract/Conclusion that stability/convergence holds unconditionally when Theorem 1 requires specific sampling or noise assumptions. |

---

## 3. Diagnosing Disappointing or Mixed Results: Where Did Failure Actually Occur?

When results look mixed or weaker than hoped, **do not pad the paper with "our study has limitations"**. First identify **which layer** failed:

| Observed Symptom | First Diagnostic Question | Principled Path Forward |
| :--- | :--- | :--- |
| **Proof breaks at a boundary case** | Is the main conclusion false, is a regularity condition missing, or does only uniqueness/rate fail? | Construct a minimal counterexample, sharpen the assumption, and preserve what genuinely holds. |
| **Theorem holds, but empirical gain is tiny** | Did the experiment actually enter the regime where the theorem's mechanism is active? Do proxy loss and evaluation metric match? | Test the active regime explicitly; if the active regime is practically empty, re-scope the research question. |
| **A simple baseline wins in some regime** | Is this a genuine Pareto trade-off, tuning asymmetry, or metric mismatch? | Run matched-budget paired controls; report the trade-off crossover honestly—never delete a working baseline. |
| **A safety / guard module never triggers** | Is non-triggering proof that nominal conditions hold, or did experiments omit stress regimes? | Separate stress-test validation (where the guard must fire) from nominal runs (where dormancy is expected). |
| **Gain relies on runtime-unavailable info** | Is that quantity an offline analytical reference (Tier B) or a claimed algorithm input (Tier A)? | Separate idealized oracle ceiling from deployable causal implementation, and re-verify the causal version. |
| **Full method improves, unclear why** | Did preprocessing, tuning, and multiple modules change simultaneously? | Run single-factor ablations (plus small $2 \times 2$ factorial checks if two modules interact). |

### Turning Boundary Regimes into Credibility Assets (The Narrowing Chain)
Simply renaming *"universally best"* to *"conditionally effective"* is **not** a contribution unless you complete the full chain:
> *Original hypothesis $\to$ Exact verifiable phenomenon that breaks it $\to$ Mechanistic cause $\to$ Checkable, non-empty condition separating success from failure $\to$ Matched verification inside vs. outside that condition $\to$ Concrete delta over closest prior work.*

1. **Locate the Crossover / Onset Region**: Sweep the governing physical or statistical parameter (e.g., SNR, sampling rate, graph sparsity, step index $k$) to estimate the onset and its resolution or uncertainty where the naive variant degrades or where the proposed mechanism transitions to neutral behavior.
2. **Explain the Crossover Mechanistically**: Connect the empirical crossover directly back to the theoretical bound or structural tension (e.g., *"When observation density exceeds $p > 0.75$, the empirical covariance is already well-conditioned, so shrinkage regularization naturally contracts toward zero gain without hurting asymptotic accuracy"*).
3. **Add a Principled Guard Only If Online-Identifiable**: If an extreme regime causes instability, check whether a **Tier A** observable indicator can detect that regime and fall back safely to a conservative baseline—and explicitly distinguish when that guard activates vs. stays dormant in nominal runs.

---

## 4. Choosing Venue Genre Early (Concise Letter vs. Full-Length Article)

Lock the paper's structural budget before drafting:
- **Short Paper / Letter (use the actual venue limit)**:
  - A focused contribution with the theory or experiments needed to establish it; counts follow the argument.
  - Cut secondary extensions, multi-case generalizations, and tutorial preliminaries; move lengthy algebraic lemmas and sensitivity tables to a compact Supplementary Material file.
- **Full-Length Journal / Conference Article (use the actual venue limit)**:
  - Allows a broader connected argument. Select theory, benchmarks, or physical validation according to the claims; none is universally required by article length.

---

## 5. Practical Prompt Recipes for Researchers (Stage 1)

Students can invoke this stage directly with prompts such as:
- *"Use `research-paper-conductor` to stress-test my current research idea: here is our baseline, our proposed modification, and our preliminary results (including where it underperforms). Identify the sharpest referee kill-argument, formulate the real structural tension, and tell me what single experiment or proof adjustment we need before drafting."*
- *"Audit all variables in `code/` and our draft notes across Tier A (online deployable), Tier B (offline oracle diagnostic), and Tier C (theoretical assumptions) so we don't accidentally overclaim."*

**Companion Skills to Pull In (If Installed)**:
- `aris-novelty-check` & `aris-kill-argument` (`L1` close-neighbor delta matrix & 200-word AE rejection test)
- `nobel-skill` (`L1` strip buzzwords and test structural necessity)
- `wenyu-literature-synthesis` (`L1` organize related work by failure boundary rather than chronological list)
