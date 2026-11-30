#!/usr/bin/env python3
"""Zero-dependency CLI preflight & verification toolkit for scientific manuscripts.

Subcommands:
  init-charter   Scaffold GOAL.md, Claim-Evidence Matrix, and clean 5-zone project directories.
  audit-latex    Audit .tex/.bib/.bbl/.log for template-squeezing hacks, citation gaps/order, and leaked markers.
  verify-bib     Verify DOIs and bibliography entries against live Crossref & DataCite APIs (rate-limited).
  check-package  Audit a submission directory or .zip archive (configurable Highlights limits, forbidden files, path leaks).

Uses ONLY the Python 3.9+ standard library. Designed for Windows, macOS, and Linux; validate in your target environment.
Static checks do not replace compilation, visual inspection, or venue-policy review.
"""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import re
import shutil
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from typing import Any

SKILL_ROOT = pathlib.Path(__file__).resolve().parent.parent

PUBLISHER_CLASSES = (
    "elsarticle",
    "ieeetran",
    "acmart",
    "revtex",
    "sn-jnl",
    "llncs",
    "svjour",
    "imanum",
    "siamart",
)

TEMPLATE_HACK_PATTERNS: list[tuple[str, re.Pattern[str], str]] = [
    (
        "linespread_override",
        re.compile(r"\\linespread\s*\{[^}]+\}"),
        "Modifies global line spacing (\\linespread); check against the actual venue template instructions.",
    ),
    (
        "baselinestretch_override",
        re.compile(r"\\renewcommand\s*\{\\baselinestretch\}"),
        "Modifies \\baselinestretch; check against the actual venue template instructions.",
    ),
    (
        "negative_vspace",
        re.compile(r"\\vspace\*?\s*\{\s*-[0-9.]+\s*(?:mm|cm|pt|in|ex|em)\s*\}"),
        "Negative spacing detected; review purpose and venue permission.",
    ),
    (
        "float_skip_squeeze",
        re.compile(
            r"\\setlength\s*\{\\(?:textfloatsep|floatsep|intextsep|abovedisplayskip|belowdisplayskip|abovecaptionskip|belowcaptionskip|arraycolsep|tabcolsep)\}"
        ),
        "Overrides official float/display/caption spacing parameters.",
    ),
]

LEAK_MARKER_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("todo_marker", re.compile(r"\b(?:TODO|FIXME|TBD|XXX)\b")),
    ("internal_qa_leak", re.compile(r"\b(?:internal_qa|SHA-256|SHA256|INTERNAL_AUDIT_ONLY|DO_NOT_UPLOAD)\b", re.I)),
    ("windows_local_path", re.compile(r"[A-Za-z]:[\\/](?:Users|Documents and Settings)[\\/]")),
    ("unix_home_path", re.compile(r"(?<![A-Za-z0-9_])/(?:Users|home)/[A-Za-z0-9_.-]+/")),
]

FORBIDDEN_ARCHIVE_NAMES = {
    ".git",
    ".github",
    "__pycache__",
    "internal_qa",
    ".ds_store",
    "thumbs.db",
}
FORBIDDEN_ARCHIVE_EXTS = {
    ".synctex.gz",
    ".aux",
    ".out",
    ".toc",
    ".fdb_latexmk",
    ".fls",
    ".bak",
    ".tmp",
}


def strip_latex_comments(text: str) -> str:
    """Remove unescaped % comments line-by-line while preserving line numbers."""
    cleaned_lines: list[str] = []
    for line in text.splitlines():
        m = re.search(r"(?<!\\)%", line)
        cleaned_lines.append(line[: m.start()] if m else line)
    return "\n".join(cleaned_lines)


def collect_tex_tree(entry_tex: pathlib.Path, visited: set[pathlib.Path] | None = None,
                     root_dir: pathlib.Path | None = None) -> list[tuple[pathlib.Path, str]]:
    """Read literal includes; missing files and cycles fail rather than silently pass.

    This is a static parser, not a TeX macro expander. Compile to validate dynamic inputs.
    """
    active = set() if visited is None else visited
    resolved = entry_tex.resolve()
    root_dir = root_dir or resolved.parent
    if resolved in active:
        raise ValueError(f"Cyclic TeX include: {resolved.name}")
    if not resolved.is_file():
        raise ValueError(f"Missing TeX input: {resolved.name}")
    active.add(resolved)
    stripped = strip_latex_comments(resolved.read_text(encoding="utf-8"))
    collected = [(resolved, stripped)]
    for match in re.finditer(r"\\(?:input|include)\s*\{([^}]+)\}", stripped):
        name = match.group(1).strip()
        if "\\" in name or "#" in name:
            raise ValueError("Dynamic input requires compiler verification; static audit cannot resolve it")
        cand = root_dir / name
        if not cand.suffix:
            cand = cand.with_suffix(".tex")
        collected.extend(collect_tex_tree(cand, active, root_dir))
    active.remove(resolved)
    return collected


def extract_citations_in_order(tex_chunks: list[tuple[pathlib.Path, str]]) -> list[str]:
    """Order citations at literal include positions (not files-first concatenation)."""
    seen: set[str] = set()
    ordered: list[str] = []
    contents = dict(tex_chunks)
    root = tex_chunks[0][0].parent
    token = re.compile(r"\\(?:(cite[a-zA-Z*]*)\s*(?:\[[^\]]*\]\s*)*|((?:input|include))\s*)\{([^}]+)\}")
    def walk(path: pathlib.Path) -> None:
        body = contents[path].split(r"\begin{thebibliography}")[0]
        for m in token.finditer(body):
            if m.group(1):
                for key in m.group(3).split(","):
                    key = key.strip()
                    if key and key not in seen:
                        seen.add(key)
                        ordered.append(key)
            else:
                child = root / m.group(3).strip()
                if not child.suffix:
                    child = child.with_suffix(".tex")
                walk(child.resolve())
    walk(tex_chunks[0][0])
    return ordered


def extract_bibitems_in_order(text: str) -> list[tuple[str, str]]:
    """Extract (key, raw_block) from \\bibitem entries in .tex or .bbl."""
    stripped = strip_latex_comments(text)
    if r"\begin{thebibliography}" not in stripped:
        return []
    bib_sec = stripped.split(r"\begin{thebibliography}", 1)[1].split(r"\end{thebibliography}", 1)[0]
    pattern = re.compile(r"\\bibitem(?:\s*\[[^\]]*\])?\s*\{([^}]+)\}")
    matches = list(pattern.finditer(bib_sec))
    items: list[tuple[str, str]] = []
    for idx, m in enumerate(matches):
        key = m.group(1).strip()
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(bib_sec)
        items.append((key, bib_sec[start:end].strip()))
    return items


def parse_bibtex_entries(bib_text: str) -> list[dict[str, str]]:
    """Lightweight stdlib parser for .bib entries (@article, @inproceedings, @book, @misc, etc.)."""
    entries: list[dict[str, str]] = []
    entry_starts = [
        m for m in re.finditer(r"@([a-zA-Z]+)\s*\{\s*([^,\s]+)\s*,", bib_text)
        if m.group(1).lower() not in {"comment", "preamble", "string"}
    ]
    for idx, m in enumerate(entry_starts):
        etype = m.group(1).lower()
        key = m.group(2).strip()
        start = m.end()
        end = entry_starts[idx + 1].start() if idx + 1 < len(entry_starts) else len(bib_text)
        block = bib_text[start:end]
        entry: dict[str, str] = {"type": etype, "key": key, "raw": block}
        for fm in re.finditer(
            r"([a-zA-Z0-9_+-]+)\s*=\s*(\{(?:[^{}]|\{[^{}]*\})*\}|\"[^\"]*\"|[0-9]+)",
            block,
            re.S,
        ):
            fname = fm.group(1).lower()
            fval = fm.group(2).strip()
            if (fval.startswith("{") and fval.endswith("}")) or (fval.startswith('"') and fval.endswith('"')):
                fval = fval[1:-1]
            entry[fname] = re.sub(r"\s+", " ", fval).strip()
        entries.append(entry)
    return entries


# ---------------------------------------------------------------------------
# Subcommand 1: init-charter
# ---------------------------------------------------------------------------
def cmd_init_charter(args: argparse.Namespace) -> int:
    proj = pathlib.Path(args.project_dir).resolve()
    for sub in ("manuscript", "supplement", "code", "outputs", "internal_qa"):
        (proj / sub).mkdir(parents=True, exist_ok=True)

    goal_src = SKILL_ROOT / "assets" / "GOAL_TEMPLATE.md"
    goal_dst = proj / "GOAL.md"
    if not goal_dst.exists() or args.force:
        txt = goal_src.read_text(encoding="utf-8")
        if args.venue:
            txt = txt.replace("<Target venue, article type, and verified format limits>", args.venue)
        if args.title:
            txt = f"<!-- Working Title: {args.title} -->\n" + txt
        goal_dst.write_text(txt, encoding="utf-8")

    matrix_src = SKILL_ROOT / "assets" / "CLAIM_EVIDENCE_MATRIX_TEMPLATE.md"
    matrix_dst = proj / "internal_qa" / "claim_evidence_matrix.md"
    if not matrix_dst.exists() or args.force:
        shutil.copyfile(matrix_src, matrix_dst)

    gitignore = proj / ".gitignore"
    ignore_lines = [
        "# Internal QA & referee triage notes (never publish in submission archives)",
        "internal_qa/",
        "*.aux",
        "*.fdb_latexmk",
        "*.fls",
        "*.log",
        "*.out",
        "*.synctex.gz",
        "__pycache__/",
        ".DS_Store",
        "Thumbs.db",
    ]
    previous = gitignore.read_text(encoding="utf-8") if gitignore.exists() else ""
    missing = [line for line in ignore_lines if line not in previous.splitlines()]
    if missing:
        gitignore.write_text(previous.rstrip() + "\n" + "\n".join(missing) + "\n", encoding="utf-8")

    print(f"[OK] Initialized 5-zone research project layout at: {proj}")
    print(f"  - Charter: {goal_dst}")
    print(f"  - Claim-Evidence Matrix: {matrix_dst}")
    print("  - Zones: manuscript/ | supplement/ | code/ | outputs/ | internal_qa/")
    return 0


# ---------------------------------------------------------------------------
# Subcommand 2: audit-latex
# ---------------------------------------------------------------------------
def cmd_audit_latex(args: argparse.Namespace) -> int:
    tex_path = pathlib.Path(args.tex).resolve()
    if not tex_path.is_file():
        print(f"[ERROR] TeX file not found: {tex_path}", file=sys.stderr)
        return 2

    chunks = collect_tex_tree(tex_path)
    issues: list[dict[str, Any]] = []

    full_main = chunks[0][1]
    docclass_m = re.search(r"\\documentclass(?:\[[^\]]*\])?\{([^}]+)\}", full_main)
    docclass = docclass_m.group(1).strip().lower() if docclass_m else "unknown"
    is_publisher_class = any(pc in docclass for pc in PUBLISHER_CLASSES)

    for fpath, stripped in chunks:
        lines = stripped.splitlines()
        for lineno, line in enumerate(lines, start=1):
            for code, pat, msg in TEMPLATE_HACK_PATTERNS:
                if pat.search(line):
                    sev = "ERROR" if is_publisher_class and args.strict_template else "WARNING"
                    issues.append({
                        "severity": sev,
                        "category": code,
                        "file": fpath.name,
                        "line": lineno,
                        "detail": msg + (" (Review actual template permission; this match alone does not establish a violation.)" if sev == "WARNING" else ""),
                        "snippet": line.strip()[:120],
                    })
            if is_publisher_class and re.search(r"\\usepackage(?:\[[^\]]*\])?\{geometry\}|\\geometry\s*\{", line):
                issues.append({
                    "severity": "ERROR" if args.strict_template else "WARNING",
                    "category": "geometry_override_on_publisher_class",
                    "file": fpath.name,
                    "line": lineno,
                    "detail": f"Overrides page geometry on official publisher class '{docclass}'.",
                    "snippet": line.strip()[:120],
                })
            for leak_code, leak_pat in LEAK_MARKER_PATTERNS:
                if leak_pat.search(line):
                    issues.append({
                        "severity": "WARNING" if leak_code == "todo_marker" else "ERROR",
                        "category": leak_code,
                        "file": fpath.name,
                        "line": lineno,
                        "detail": f"Potential draft/internal/path leak ({leak_code}) in LaTeX source.",
                        "snippet": line.strip()[:120],
                    })

    # Citation <-> Bibliography parity
    cited_keys = extract_citations_in_order(chunks)
    bib_keys_ordered: list[str] = []
    for _, stripped in chunks:
        bib_keys_ordered.extend(k for k, _ in extract_bibitems_in_order(stripped))

    bbl_path = tex_path.with_suffix(".bbl")
    if not bib_keys_ordered and bbl_path.is_file():
        bib_keys_ordered.extend(k for k, _ in extract_bibitems_in_order(bbl_path.read_text(encoding="utf-8", errors="replace")))

    bib_file_keys: set[str] = set()
    if args.bib:
        bp = pathlib.Path(args.bib).resolve()
        if not bp.is_file():
            raise ValueError("Explicit bibliography file does not exist")
        if bp.is_file():
            bib_file_keys = {e["key"] for e in parse_bibtex_entries(bp.read_text(encoding="utf-8", errors="replace"))}
    else:
        for bm in re.finditer(r"\\bibliography\s*\{([^}]+)\}", full_main):
            for bname in bm.group(1).split(","):
                cand = tex_path.parent / bname.strip()
                if not cand.suffix:
                    cand = cand.with_suffix(".bib")
                if cand.is_file():
                    bib_file_keys.update(e["key"] for e in parse_bibtex_entries(cand.read_text(encoding="utf-8", errors="replace")))

    known_bib_keys = set(bib_keys_ordered) | bib_file_keys
    if cited_keys:
        missing_in_bib = [k for k in cited_keys if k not in known_bib_keys]
        for mk in missing_in_bib:
            issues.append({
                "severity": "ERROR",
                "category": "missing_bib_entry",
                "file": tex_path.name,
                "line": 0,
                "detail": f"Key '{mk}' is cited in text but missing from bibliography.",
            })
    if bib_keys_ordered:
        uncited = [k for k in bib_keys_ordered if k not in set(cited_keys)]
        for uk in uncited:
            issues.append({
                "severity": "WARNING",
                "category": "uncited_bibitem",
                "file": tex_path.name,
                "line": 0,
                "detail": f"Bibliography item '{uk}' is never cited in body text.",
            })
        common_cited = [k for k in cited_keys if k in set(bib_keys_ordered)]
        common_bib = [k for k in bib_keys_ordered if k in set(cited_keys)]
        if common_cited != common_bib and not args.allow_nonsequential_bib:
            issues.append({
                "severity": "WARNING",
                "category": "nonsequential_bibitem_order",
                "file": tex_path.name,
                "line": 0,
                "detail": "Bibliography \\bibitem order differs from first-citation order in text (check if venue uses numbered appearance order).",
            })

    # Optional .log inspection
    log_path = pathlib.Path(args.log).resolve() if args.log else tex_path.with_suffix(".log")
    log_summary: dict[str, int] = {}
    if log_path.is_file():
        log_txt = log_path.read_text(encoding="utf-8", errors="replace")
        undef_refs = re.findall(r"LaTeX Warning: Reference `([^']+)' on page", log_txt)
        undef_cites = re.findall(r"LaTeX Warning: Citation `([^']+)' on page", log_txt)
        mult_labels = re.findall(r"LaTeX Warning: Label `([^']+)' multiply defined", log_txt)
        overfull_h = re.findall(r"Overfull \\hbox \(([0-9.]+)pt too wide\)", log_txt)
        log_summary = {
            "undefined_references": len(undef_refs),
            "undefined_citations": len(undef_cites),
            "multiply_defined_labels": len(mult_labels),
            "overfull_hbox_gt_3pt": sum(1 for pt in overfull_h if float(pt) > 3.0),
        }
        if undef_refs:
            issues.append({"severity": "ERROR", "category": "log_undefined_ref", "file": log_path.name, "line": 0, "detail": f"Undefined references: {sorted(set(undef_refs))}"})
        if undef_cites:
            issues.append({"severity": "ERROR", "category": "log_undefined_cite", "file": log_path.name, "line": 0, "detail": f"Undefined citations: {sorted(set(undef_cites))}"})
        if mult_labels:
            issues.append({"severity": "ERROR", "category": "log_multiply_defined_label", "file": log_path.name, "line": 0, "detail": f"Multiply-defined labels: {sorted(set(mult_labels))}"})
        for pt in overfull_h:
            if float(pt) > 3.0:
                issues.append({"severity": "WARNING", "category": "overfull_hbox", "file": log_path.name, "line": 0, "detail": f"Overfull \\hbox ({pt}pt too wide) in compiled log."})

    report = {
        "entry_tex": str(tex_path),
        "documentclass": docclass,
        "files_scanned": len(chunks),
        "unique_citations_in_text": len(cited_keys),
        "bibitems_found": len(bib_keys_ordered) or len(bib_file_keys),
        "log_summary": log_summary,
        "build_log_checked": log_path.is_file(),
        "scope": "Static literal-input audit; not a TeX compilation or full macro expansion.",
        "error_count": sum(1 for i in issues if i["severity"] == "ERROR"),
        "warning_count": sum(1 for i in issues if i["severity"] == "WARNING"),
        "issues": issues,
    }

    if args.json_out:
        out_p = pathlib.Path(args.json_out).resolve()
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")

    print(
        f"[audit-latex] class={docclass} | files={len(chunks)} | cites={len(cited_keys)} | "
        f"errors={report['error_count']} | warnings={report['warning_count']}"
    )
    for item in issues:
        loc = f"{item['file']}:{item['line']}" if item.get("line") else item["file"]
        print(f"  [{item['severity']}] ({item['category']}) {loc} -> {item['detail']}")
    return 1 if report["error_count"] > 0 else 0


# ---------------------------------------------------------------------------
# Subcommand 3: verify-bib (Rate-limited Crossref + DataCite verifier)
# ---------------------------------------------------------------------------
class MonotonicRateLimiter:
    def __init__(self, min_interval_sec: float = 1.0) -> None:
        self.min_interval = min_interval_sec
        self._last = 0.0

    def wait(self) -> None:
        now = time.monotonic()
        elapsed = now - self._last
        if elapsed < self.min_interval:
            time.sleep(self.min_interval - elapsed)
        self._last = time.monotonic()


def http_get_json(url: str, limiter: MonotonicRateLimiter, mailto: str | None = None, max_retries: int = 3) -> dict[str, Any] | None:
    ua = "research-paper-conductor/1.0"
    if mailto:
        ua += f" (mailto:{mailto})"
    headers = {"User-Agent": ua, "Accept": "application/json"}
    backoff = 1.5
    for attempt in range(max_retries):
        limiter.wait()
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                return json.loads(resp.read().decode("utf-8", errors="replace"))
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                return None
            if exc.code in (429, 500, 502, 503, 504) and attempt + 1 < max_retries:
                time.sleep(backoff ** (attempt + 1))
                continue
            return None
        except Exception:
            if attempt + 1 < max_retries:
                time.sleep(backoff ** (attempt + 1))
                continue
            return None
    return None


def token_set(s: str) -> set[str]:
    clean = re.sub(r"\\[a-zA-Z]+|\{|\}|\$", " ", s.lower())
    return {w for w in re.findall(r"[a-z0-9]{3,}", clean) if w not in {"the", "and", "for", "with", "from", "via", "under", "using"}}


def cmd_verify_bib(args: argparse.Namespace) -> int:
    inp = pathlib.Path(args.input).resolve()
    if not inp.is_file():
        print(f"[ERROR] Input file not found: {inp}", file=sys.stderr)
        return 2

    raw = inp.read_text(encoding="utf-8", errors="replace")
    records: list[dict[str, str]] = []
    if inp.suffix.lower() == ".bib":
        for e in parse_bibtex_entries(raw):
            records.append({
                "key": e["key"],
                "title": e.get("title", ""),
                "year": e.get("year", ""),
                "doi": e.get("doi", ""),
                "raw": e["raw"],
            })
    else:
        for key, blk in extract_bibitems_in_order(raw):
            doi_m = re.search(r"(10\.\d{4,9}/[-._;()/:A-Za-z0-9]+)", blk)
            yr_m = re.search(r"\b(19\d{2}|20\d{2})\b", blk)
            records.append({
                "key": key,
                "title": re.sub(r"\s+", " ", blk),
                "year": yr_m.group(1) if yr_m else "",
                "doi": doi_m.group(1).rstrip(".,;}") if doi_m else "",
                "raw": blk,
            })

    if not records:
        print("[ERROR] No bibliography entries parsed; nothing was verified.", file=sys.stderr)
        return 2

    if args.limit and args.limit > 0:
        records = records[: args.limit]

    limiter = MonotonicRateLimiter(min_interval_sec=1.0)
    results: list[dict[str, Any]] = []
    verified_count = 0
    warning_count = 0

    for rec in records:
        doi = rec["doi"].strip()
        doi = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", doi, flags=re.I)
        is_arxiv = "arxiv" in rec["raw"].lower() or "10.48550/arxiv" in doi.lower()
        status = "UNVERIFIED"
        note = ""
        resolved_title = ""
        resolved_venue = ""
        resolved_year = ""

        if doi:
            cr_url = f"https://api.crossref.org/works/{urllib.parse.quote(doi, safe='')}"
            data = http_get_json(cr_url, limiter, args.mailto)
            if data and "message" in data:
                msg = data["message"]
                titles = msg.get("title") or []
                resolved_title = titles[0] if titles else ""
                containers = msg.get("container-title") or []
                resolved_venue = containers[0] if containers else ""
                issued = (msg.get("issued") or {}).get("date-parts", [[None]])[0][0]
                resolved_year = str(issued) if issued else ""
                overlap = 0.0
                if rec["title"] and resolved_title:
                    t_ref = token_set(resolved_title)
                    t_loc = token_set(rec["title"])
                    overlap = len(t_ref & t_loc) / max(1, len(t_ref))
                if overlap >= 0.55:
                    status = "TITLE_MATCH_CROSSREF"
                    verified_count += 1
                else:
                    status = "MISMATCH_WARNING"
                    warning_count += 1
                    note = f"DOI resolved to '{resolved_title}' (token overlap={overlap:.2f}); verify against local entry."
            else:
                dc_url = f"https://api.datacite.org/dois/{urllib.parse.quote(doi, safe='')}"
                dc = http_get_json(dc_url, limiter, args.mailto)
                if dc and "data" in dc:
                    attrs = dc["data"].get("attributes", {})
                    titles = attrs.get("titles") or []
                    resolved_title = titles[0].get("title", "") if titles else ""
                    resolved_year = str(attrs.get("publicationYear", ""))
                    t_ref = token_set(resolved_title)
                    overlap = len(t_ref & token_set(rec["title"])) / max(1, len(t_ref))
                    if t_ref and overlap >= 0.55:
                        status = "TITLE_MATCH_DATACITE"
                        verified_count += 1
                    else:
                        status = "MISMATCH_WARNING"
                        warning_count += 1
                        note = "DataCite title differs or is absent; inspect the entry."
                else:
                    status = "DOI_UNRESOLVED"
                    warning_count += 1
                    note = "No usable metadata retrieved. Not-found, network, and service failures are not distinguished; do not infer an invalid DOI."
        else:
            # Query Crossref bibliographic search by title/raw string
            q = urllib.parse.quote(re.sub(r"\\[a-zA-Z]+|\{|\}", " ", rec["title"])[:180])
            search_url = f"https://api.crossref.org/works?query.bibliographic={q}&rows=1"
            sdata = http_get_json(search_url, limiter, args.mailto)
            items = ((sdata or {}).get("message") or {}).get("items") or []
            if items:
                top = items[0]
                cand_title = (top.get("title") or [""])[0]
                t_ref = token_set(cand_title)
                t_loc = token_set(rec["title"])
                overlap = len(t_ref & t_loc) / max(1, len(t_ref)) if t_ref else 0.0
                if overlap >= 0.70:
                    status = "QUERY_CANDIDATE_REVIEW"
                    warning_count += 1
                    resolved_title = cand_title
                    resolved_venue = (top.get("container-title") or [""])[0]
                    note = f"Matched Crossref DOI: {top.get('DOI', '')}"
                else:
                    status = "MANUAL_CHECK_NEEDED"
                    warning_count += 1
                    note = "No exact DOI in entry; top Crossref query had low title overlap (typical for books/manuals)."

        if status == "UNVERIFIED":
            warning_count += 1
            note = "No usable metadata candidate retrieved; manual verification required."
        if rec["year"] and resolved_year and rec["year"] != resolved_year:
            if status.startswith("TITLE_MATCH"):
                verified_count -= 1
                warning_count += 1
            status = "YEAR_REVIEW"
            note = "Local and remote years differ; check online-first versus issue dates."
        if status.startswith("TITLE_MATCH"):
            note = "Heuristic title match only. Check authors, venue, volume/pages, version, and citation support manually."

        if is_arxiv and rec["title"]:
            q = urllib.parse.quote(re.sub(r"\\[a-zA-Z]+|\{|\}", " ", rec["title"])[:160])
            pub_check = http_get_json(f"https://api.crossref.org/works?query.title={q}&rows=2", limiter, args.mailto)
            for it in ((pub_check or {}).get("message") or {}).get("items") or []:
                if it.get("type") in {"journal-article", "proceedings-article"}:
                    cand_t = (it.get("title") or [""])[0]
                    t_ref = token_set(cand_t)
                    if t_ref and len(t_ref & token_set(rec["title"])) / len(t_ref) >= 0.80:
                        note = (note + " | " if note else "") + (
                            f"Preprint alert: formal publication may exist ({(it.get('container-title') or [''])[0]}, DOI: {it.get('DOI')})."
                        )
                        break

        results.append({
            "key": rec["key"],
            "doi": doi,
            "status": status,
            "resolved_title": resolved_title,
            "resolved_venue": resolved_venue,
            "resolved_year": resolved_year,
            "note": note,
        })

    summary = {
        "input_file": str(inp),
        "total_entries": len(records),
        "heuristic_title_matches": verified_count,
        "scope": "Metadata screening, not full reference or cited-claim verification.",
        "warnings_or_manual_checks": warning_count,
        "entries": results,
    }

    if args.out:
        out_p = pathlib.Path(args.out).resolve()
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"[verify-bib] Checked {len(records)} entries -> heuristic-title-matches={verified_count}, manual/warnings={warning_count}")
    for r in results:
        if r["status"] not in {"TITLE_MATCH_CROSSREF", "TITLE_MATCH_DATACITE"} or r["note"]:
            print(f"  [{r['status']}] {r['key']} -> {r['note'] or r['resolved_title']}")
    return 1 if warning_count else 0


# ---------------------------------------------------------------------------
# Subcommand 4: check-package (Submission folder / zip / Highlights / privacy)
# ---------------------------------------------------------------------------
def extract_docx_paragraphs(docx_bytes_or_path: pathlib.Path | bytes) -> list[str]:
    """Read non-empty paragraph strings from a .docx OOXML file using stdlib zipfile + ElementTree."""
    import io

    zf_target: Any = io.BytesIO(docx_bytes_or_path) if isinstance(docx_bytes_or_path, bytes) else docx_bytes_or_path
    paragraphs: list[str] = []
    with zipfile.ZipFile(zf_target, "r") as zf:
        if "word/document.xml" not in zf.namelist():
            raise ValueError("DOCX lacks word/document.xml")
        xml_bytes = zf.read("word/document.xml")
    root = ET.fromstring(xml_bytes)
    if root.tag != "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}document":
        raise ValueError("DOCX main part is not a WordprocessingML document")
    for elem in root.iter():
        if elem.tag.endswith("}p"):
            texts = [t.text for t in elem.iter() if t.tag.endswith("}t") and t.text]
            joined = "".join(texts).strip()
            if joined:
                paragraphs.append(joined)
    return paragraphs


def check_highlights_lines(lines: list[str], max_chars: int, min_bullets: int = 3, max_bullets: int = 5) -> list[str]:
    problems: list[str] = []
    bullets: list[str] = []
    for ln in lines:
        s = ln.strip()
        if not s or s.lower() in {"highlights", "research highlights", "# highlights"}:
            continue
        s = re.sub(r"^(?:[-*•]|\d+[.)])\s*", "", s).strip()
        if s:
            bullets.append(s)
    if not (min_bullets <= len(bullets) <= max_bullets):
        problems.append(f"Highlights has {len(bullets)} bullet(s); configured range is {min_bullets} to {max_bullets}.")
    for idx, b in enumerate(bullets, start=1):
        if len(b) > max_chars:
            problems.append(f"Highlight #{idx} is {len(b)} chars (exceeds {max_chars}-char limit incl. spaces): '{b}'")
    return problems


def cmd_check_package(args: argparse.Namespace) -> int:
    target = pathlib.Path(args.path).resolve()
    if not target.exists():
        print("[ERROR] Package path does not exist", file=sys.stderr)
        return 2
    errors: list[str] = []
    warnings: list[str] = []
    custom_pats = [re.compile(p, re.I) for p in (args.forbid_pattern or [])]
    profile = args.profile
    if profile == "auto":
        marker = target / "skills" / "research-paper-conductor" / "SKILL.md"
        profile = "skill-source" if marker.is_file() and re.search(
            r"(?m)^name: research-paper-conductor$", marker.read_text(encoding="utf-8")) else "submission"
    patterns = [(c, p) for c, p in LEAK_MARKER_PATTERNS
                if profile == "submission" or c not in {"todo_marker", "internal_qa_leak"}]

    def inspect_entry(name: str, data: bytes | None) -> None:
        parts = pathlib.PurePosixPath(name.replace("\\", "/")).parts
        if ".." in parts or name.startswith(("/", "\\")) or re.match(r"^[A-Za-z]:", name):
            errors.append(f"Unsafe archive path: {name}")
        for part in parts:
            if part.lower() in FORBIDDEN_ARCHIVE_NAMES and not (profile == "skill-source" and part.lower() == ".github"):
                errors.append(f"Internal/system item in package: {name}")
        for pat in custom_pats:
            if pat.search(name):
                errors.append(f"Custom forbidden pattern matched filename: {name}")
        if data is None:
            return
        low = name.lower()
        if any(low.endswith(e) for e in FORBIDDEN_ARCHIVE_EXTS):
            warnings.append(f"Build/temporary artifact: {name}")
        content = ""
        if low.endswith((".tex", ".bib", ".bbl", ".sty", ".cls", ".txt", ".md", ".json", ".csv", ".py", ".yaml", ".yml", ".toml")) or pathlib.PurePosixPath(name).name.lower() in {"license", ".gitignore"}:
            try:
                content = data.decode("utf-8-sig")
            except UnicodeError:
                errors.append(f"Text could not be decoded as UTF-8: {name}")
        elif low.endswith(".docx"):
            try:
                content = "\n".join(extract_docx_paragraphs(data))
                warnings.append(f"DOCX body text only; inspect metadata, headers, images and embedded objects separately: {name}")
            except (ValueError, OSError, zipfile.BadZipFile, ET.ParseError, KeyError):
                errors.append(f"Unreadable or malformed DOCX: {name}")
        else:
            warnings.append(f"Content not inspected automatically (including nested archives): {name}")
        for code, pat in patterns:
            if pat.search(content):
                errors.append(f"Potential leak '{code}' in {name}; inspect context before release")
        for pat in custom_pats:
            if pat.search(content):
                errors.append(f"Custom forbidden pattern matched contents: {name}")

    def linked(p: pathlib.Path) -> bool:
        return p.is_symlink() or bool(getattr(p.lstat(), "st_file_attributes", 0) & 0x400)

    file_count = 0
    if target.is_file() and target.suffix.lower() == ".zip":
        with zipfile.ZipFile(target) as zf:
            for info in zf.infolist():
                if (info.external_attr >> 16) & 0o170000 == 0o120000:
                    errors.append(f"Symlink archive entry: {info.filename}")
                    continue
                if not info.is_dir():
                    file_count += 1
                inspect_entry(info.filename, None if info.is_dir() else zf.read(info))
    elif target.is_dir():
        for root, dirs, files in os.walk(target):
            rel = pathlib.Path(root).relative_to(target)
            if args.ignore_git and rel == pathlib.Path(".") and ".git" in dirs:
                dirs.remove(".git")
            for d in dirs[:]:
                path = pathlib.Path(root) / d
                if linked(path):
                    errors.append(f"Linked directory not followed: {rel / d}")
                    dirs.remove(d)
                else:
                    inspect_entry((rel / d).as_posix(), None)
            for f in files:
                path = pathlib.Path(root) / f
                file_count += 1
                if linked(path):
                    errors.append(f"Linked file not followed: {rel / f}")
                else:
                    inspect_entry((rel / f).as_posix(), path.read_bytes())
    else:
        file_count = 1
        inspect_entry(target.name, target.read_bytes())
    if args.highlights:
        hp = pathlib.Path(args.highlights)
        try:
            lines = extract_docx_paragraphs(hp) if hp.suffix.lower() == ".docx" else hp.read_text(encoding="utf-8-sig").splitlines()
            if not (0 < args.min_highlight_bullets <= args.max_highlight_bullets) or args.max_highlight_chars <= 0:
                raise ValueError("Invalid Highlights limits")
            errors.extend(check_highlights_lines(lines, args.max_highlight_chars, args.min_highlight_bullets, args.max_highlight_bullets))
        except (OSError, ValueError, zipfile.BadZipFile, ET.ParseError, KeyError):
            errors.append("Highlights file or configured limits could not be validated")
    print(f"[check-package] profile={profile} | scanned={file_count} | errors={len(errors)} | warnings={len(warnings)}")
    for e in errors:
        print(f"  [ERROR] {e}")
    for w in warnings:
        print(f"  [WARNING] {w}")
    return 1 if errors else 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Research & Paper Conductor — Zero-Dependency Manuscript Preflight CLI")
    sub = p.add_subparsers(dest="command", required=True)

    p_init = sub.add_parser("init-charter", help="Initialize GOAL.md, Claim-Evidence Matrix, and 5-zone layout")
    p_init.add_argument("--project-dir", required=True, help="Target project root directory")
    p_init.add_argument("--title", default="", help="Optional working manuscript title")
    p_init.add_argument("--venue", default="", help="Optional target journal or conference")
    p_init.add_argument("--force", action="store_true", help="Overwrite existing GOAL.md / matrix")
    p_init.set_defaults(func=cmd_init_charter)

    p_tex = sub.add_parser("audit-latex", help="Audit LaTeX source, citations, and build logs")
    p_tex.add_argument("--tex", required=True, help="Path to main .tex file")
    p_tex.add_argument("--bib", default="", help="Optional explicit .bib path")
    p_tex.add_argument("--log", default="", help="Optional explicit .log path")
    p_tex.add_argument("--allow-nonsequential-bib", action="store_true", help="Allow alphabetical/non-appearance bib order")
    p_tex.add_argument("--strict-template", action="store_true", help="Treat publisher-class spacing overrides as errors only when the venue forbids them")
    p_tex.add_argument("--json-out", default="", help="Optional JSON report path")
    p_tex.set_defaults(func=cmd_audit_latex)

    p_bib = sub.add_parser("verify-bib", help="Verify bibliography DOIs & titles via Crossref and DataCite")
    p_bib.add_argument("--input", required=True, help="Path to .bib, .bbl, or .tex containing \\bibitem")
    p_bib.add_argument("--out", default="", help="Optional JSON output file path")
    p_bib.add_argument("--mailto", default="", help="Optional polite-pool email for Crossref User-Agent")
    p_bib.add_argument("--limit", type=int, default=0, help="Optional cap on number of entries to query")
    p_bib.set_defaults(func=cmd_verify_bib)

    p_pkg = sub.add_parser("check-package", help="Audit submission folder/zip, Highlights length, and leak patterns")
    p_pkg.add_argument("--path", required=True, help="Submission directory or .zip file")
    p_pkg.add_argument("--profile", choices=["auto", "submission", "skill-source"], default="auto", help="Auto recognizes this Skill source tree; submission flags draft markers; both check paths and custom patterns")
    p_pkg.add_argument("--min-highlight-bullets", type=int, default=3, help="Configured minimum, not a universal journal rule")
    p_pkg.add_argument("--max-highlight-bullets", type=int, default=5, help="Configured maximum, not a universal journal rule")
    p_pkg.add_argument("--highlights", default="", help="Optional Highlights .docx/.txt/.md to validate bullet lengths")
    p_pkg.add_argument("--max-highlight-chars", type=int, default=85, help="Max characters per Highlight bullet (default: 85)")
    p_pkg.add_argument("--forbid-pattern", action="append", default=[], help="Custom regex pattern(s) that must NOT appear anywhere")
    p_pkg.add_argument("--ignore-git", action="store_true", help="Ignore top-level .git directory when scanning a git working tree")
    p_pkg.set_defaults(func=cmd_check_package)

    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except (OSError, ValueError, zipfile.BadZipFile, ET.ParseError, re.error) as exc:
        print(f"[ERROR] {type(exc).__name__}: validation could not complete", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
