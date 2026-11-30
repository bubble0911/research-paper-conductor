# Module 05 — Native Template Discipline, Bibliography Verification & Submission Pre-Flight

Use this module during final manuscript formatting, bibliography cleanup, ancillary file generation (`Abstract`, `Highlights`, `Cover Letter`, `LaTeX_source.zip`), online portal upload, and post-upload PDF proof verification.

> Examples, counts, and section patterns here are illustrative. Adapt them to the research question, evidence, and current venue rules; they are not project results or mandatory quotas.

---

## 1. Native Template and Authorized Configuration

Check the venue's current template and author instructions. Unauthorized page squeezing can violate format requirements and harm readability. A spacing command by itself does not establish a violation; some templates explicitly prescribe such settings.

### Review Custom Overrides Against the Actual Rules
- Do not make unauthorized changes to `\linespread{...}` or `\renewcommand{\baselinestretch}{...}`.
- Do not override without template permission official class margins or `\geometry{...}` when using publisher classes (`elsarticle`, `IEEEtran`, `acmart`, `revtex4-2`, `sn-jnl`, `llncs`, NeurIPS/ICML/ICLR `.sty`).
- Avoid globally crushing float/equation spacing (`\setlength{\textfloatsep}{2pt}`, `\setlength{\abovedisplayskip}{2pt}`) or litter headings with `\vspace{-4mm}`.
- Do not shrink without template permission body or caption font sizes below class defaults.

### Legitimate Ways to Fit Page Limits Cleanly
1. **Trim 1–3 Word Paragraph Widow Lines (`精准压尾行`)**: Scan the compiled PDF for paragraphs whose final line contains only 1–3 short words. Tightening 2–3 wordy phrases inside that paragraph recovers a full line of vertical space invisibly!
2. **Inline Simple Single-Use Expressions**: Keep numbered display equations for referenced formulas and key steps; fold trivial intermediate definitions ($a := b + c$) inline where readable.
3. **Eliminate Throat-Clearing Clauses**: Cut `"It is important to note that"`, `"In order to"`, `"As can be clearly seen from Figure 2, it shows that"` $\to$ `"Figure 2 shows that"`.
4. **Move Secondary Algebra & Sweeps to Supplement**: Keep proof intuition and primary theorem proofs in Main Text; place routine technical lemmas and extended sensitivity tables in `Supplementary_material.pdf`.

---

## 2. Three-Layer Bibliography & Citation Verification

AI-generated or copy-pasted `.bib`/`.bbl` entries frequently suffer from wrong volumes/pages, stale arXiv preprints that have since been formally published, duplicate keys, or uncited entries.

Run `scripts/paper_preflight.py audit-latex` and `verify-bib` plus manual spot-checks across three layers:

1. **Citation Resolution and Printed Bibliography Relevance**
   - Every `\cite{key}` resolves (`0` `[?]` warnings in `.log`).
   - Every printed reference supports a citation or an explicit bibliographic purpose permitted by the venue. A source `.bib` database may contain unused entries without printing them.
   - For numbered styles (`elsarticle-num`, `IEEEtran`), verify numbering follows exact appearance order `[1], [2], ...` (or alphabetical if mandated by the venue).
2. **Live Crossref / DataCite Metadata Verification**
   - Confirm each DOI resolves and matches **first/last author surnames, exact paper title, journal/proceedings name, publication year, volume/issue, and page/article-number range**.
   - Check whether any cited `arXiv` preprint now has a peer-reviewed journal/conference version—if so, verify version equivalence and cite the version that supports the statement, normally the final publication.
3. **Formatting & Capitalization Consistency**
   - Protect proper nouns and acronyms in BibTeX titles with braces (`{Kalman}`, `{Lyapunov}`, `{Bayesian}`, `{Monte Carlo}`, `{PDE}`, `{3D}`, `{II}`) so BibTeX does not lowercase them into `kalman` or `bayesian`.
   - Standardize page ranges with en-dashes (`1024--1038`) and consistent journal abbreviation style (ISO4 abbreviated vs. full title per venue house style).

---

## 3. Ancillary Submission Files (`Cover Letter`, `Highlights`, `Declarations`, `Zip`)

1. **Cover Letter (usually concise; follow actual instructions)**
   - **Addressee Pitfall**: A generic **`Dear Editors at <Journal Name>,`** avoids guessing. A named editor is also appropriate when verified; the addressee need not be the ultimately assigned handling editor.
   - **Suggested Content (combine or split paragraphs as needed)**:
     - P1: Manuscript title, article type (e.g., *Original Research / Short Communication*), target journal.
     - P2: Core problem, mechanism insight, and 2–3 concrete theoretical/empirical highlights (scope-accurate, zero hype).
     - P3: Why this specific journal's readership cares + note on accompanying Supplementary Material (if any).
     - P4: Standard originality / non-duplication / co-author approval confirmation + corresponding author contact block.
   - **Visual Check**: Export/render to PNG and verify it fits comfortably on **1 page** without cramped margins or orphan signature blocks on page 2.
2. **Highlights (Check Venue-Specific Rules First)**
   - First verify whether the target journal requires, recommends, or omits Highlights, and check its exact bullet count and character-counting rule (for example, some journals specify **3–5 bullets**, each **$\le 85$ characters including spaces**, whereas other publishers differ).
   - Pack each bullet with **concrete mechanism + verified outcome/number**, avoiding undefined private notation (`$\mathcal{G}_\theta$`) that fails plain-text portal rendering.
   - Verify exact character counts via `scripts/paper_preflight.py check-package --highlights ... --max-highlight-chars <limit>`.
3. **Declarations (Author Policy Sovereignty & Actual Tool Role)**
   - **Conflict of Interest / Funding / CRediT / Data & Code Availability / Declaration of Generative AI**: Verify 100% consistency across the manuscript backmatter, Cover Letter, and online portal fields.
   - Many publisher policies distinguish basic grammar/spelling checks from substantive text restructuring or research-process assistance—record actual usage truthfully against the target publisher's live policy, and never use prose polishers to evade required disclosure.
   - **Strict Rule**: **Never** add, delete, or rewrite an author's AI-use disclosure, funding grant number, open-access/preprint election, or author order without **explicit user instruction and confirmation**.
4. **Clean `LaTeX_source.zip` Standalone Build Gate**
   - Unpack `LaTeX_source.zip` into a **brand-new empty temporary directory** outside the repository and compile from scratch (`pdflatex -> bibtex -> pdflatex -> pdflatex`).
   - Confirm:
     - `0` missing files (`../figures/` relative paths outside the zip will break journal servers!);
     - `.bbl` file included alongside `.bib` (many publisher systems run `pdflatex` without `bibtex`);
     - **Zero** `internal_qa/`, `.git/`, `.DS_Store`, `Thumbs.db`, `.synctex.gz`, unused figure versions, or Supplementary source files mixed into the Main Manuscript source zip (unless the venue explicitly bundles them).

---

## 4. Online Submission Portal & Post-Build PDF Proof Traps

Watch out for these common last-mile mismatches on Editorial Manager / ScholarOne / OpenReview:
1. **Keyword Count Cap**: Check the live field limit. If it differs from the manuscript, verify the applicable rule and agree the indexed subset or revision with the author; do not infer a universal cap or silent exemption.
2. **Plain-Text Abstract Math Stripping**: Pasting `$L_2$` or `\mathbb{R}^n` into a portal's plain-text Abstract box produces broken raw TeX in reviewer invitation emails! Prepare a clean Unicode/plain-text mirror (`L2`, `R^n`, `<=`) for the portal textbox while keeping proper LaTeX in `Manuscript.pdf`.
3. **File Item-Type Order & Labeling**: Label `Manuscript`, `LaTeX Source Files`, `Supplementary Material (for online publication)`, `Highlights`, and `Cover Letter` with their exact portal item types so Reviewer PDF merges put files in the right order (and keep Cover Letter hidden from double-blind reviewers when applicable).
4. **Portal-vs-Guideline Discrepancies**: When the live portal differs from static author guidelines (e.g., fewer keyword slots, or no `LaTeX source` item type during PDF-only initial screening), **never mislabel files** (never upload a source `.zip` disguised as a Figure or Reader Supplement) and never claim an unconfirmed exemption—verify whether initial submission is PDF-only or query editorial support.
5. **Compare the Three Real Objects Before Clicking Submit**:
   - **(1) Frozen local release files** $\leftrightarrow$ **(2) Live portal uploaded file list & metadata fields** $\leftrightarrow$ **(3) Downloaded portal-built merged PDF proof**.
   - Download and visually inspect the actual publisher-generated PDF proof (never rely on local previews alone) for missing vector fonts, garbled math glyphs, duplicated title pages, broken supplement numbering, or leaked internal files. Formal submission requires the author's explicit approval; file preparation alone is not permission to submit.

---

## 5. Practical Prompt Recipes for Researchers (Stage 6)

- *"Our manuscript is 12 lines over the 10-page limit on the official template. Without touching `\linespread`, margins, or float skips, identify 1–3 word paragraph widow lines and wordy clauses we can tighten to fit cleanly inside 10 pages."*
- *"Run `paper_preflight.py` (`audit-latex`, `verify-bib`, `check-package`) on our submission folder, test-compile `LaTeX_source.zip` in an isolated temp folder, screen DOI metadata via Crossref and manually verify remaining bibliographic fields and citation support, and check Highlights character counts and Cover Letter single-page layout."*

**Companion Skills to Pull In (If Installed)**:
- `imbad-academic-writing` (`L3` LaTeX hygiene & citation verification)
- `scipilot-suite` (`L3` `writing_lint.py` & visual QA checklist)
- `docx` & `pdf` (`L3` surgical OOXML `.docx` formatting for Cover Letter/Highlights/Abstract & PDF-to-PNG page rendering inspection)
