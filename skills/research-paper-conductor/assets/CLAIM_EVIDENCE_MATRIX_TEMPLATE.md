# Claim–Evidence–Code Parity Matrix (`internal_qa/claim_evidence_matrix.md`)

> All example rows and numbers below are fictional placeholders, not measured or proved results. Replace them with project evidence before assigning a verified status.

> Store filled copies of this matrix inside `internal_qa/` (never inside the submission `.zip`). Every major claim in Title, Abstract, Highlights, Introduction, Theorems, and Conclusion must map to a verified proof or reproducible script output with matching scope.

| ID | Claim Location | Exact Manuscript Statement (Summary) | Quantifier & Scope (`\forall` / `\exists` / Regime) | Supporting Theorem or Figure/Table | Reproducing Code Path & Function/Line | Residual Limitation / Honest Boundary | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| C1 | Title & Abstract | `<e.g., Reduces estimation error variance under sparse observations>` | `<Sparse regime p in [0.05, 0.35], paired 50 seeds>` | `Theorem 1`; `Fig. 2(b)`, `Table 1` | `code/run_benchmark.py:L142` (`seed_list=0..49`) | `<Neutralizes toward baseline when p > 0.8 (dense regime); noted in Sec. 4.2>` | `EXAMPLE_NOT_EVIDENCE` |
| C2 | Intro Contrib. 1 | `<e.g., Establishes a reconstruction error estimate for a stated image class>` | `<Under local coercivity Assumption 2; step size eta <= eta_max>` | `Theorem 2` (`Sec. 3.2`), `Lemma S2` (`Supp. Sec. S1`) | `code/verify_bound.py:L58` | `<Requires the stated sampling and noise assumptions>` | `EXAMPLE_NOT_EVIDENCE` |
| C3 | Highlights #2 | `<e.g., Cuts worst-case peak error by 31.4% across 50 paired trials>` | `<<= 85 chars incl. spaces; matches Table 1 row 4 exactly>` | `Table 1` | `outputs/summary_metrics.json` (`peak_err_reduction_pct`) | `<Same architecture & compute budget as Baseline A>` | `EXAMPLE_NOT_EVIDENCE` |
