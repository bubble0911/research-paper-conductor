#!/usr/bin/env python3
"""Companion Open-Source Skills Catalog & Install Command Generator.

Helps researchers inspect which companion skills are already installed across Codex,
Claude Code, and Antigravity, and prints optional install command suggestions by tier; inspect upstream code and licenses before running them.
"""

from __future__ import annotations

import argparse
import os
import pathlib
import sys

COMPANIONS = [
    {
        "tier": 1,
        "id": "aris-research-suite",
        "name": "ARIS Research Suite (Novelty, Kill-Argument, Proof Audit, Experiment Plan, Claim Audit)",
        "repo": "wanshuiyin/Auto-claude-code-research-in-sleep",
        "url": "https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep",
        "detect_names": ["aris-novelty-check", "aris-kill-argument", "aris-proof-audit", "research-lit", "Auto-claude-code-research-in-sleep"],
        "stages": "Idea Stress-Test, Proof Audit, Causal Ablations, Pre-Review",
    },
    {
        "tier": 1,
        "id": "imbad-academic-research",
        "name": "Academic Research Skills (LaTeX Hygiene, Citation Audit & Rebuttal Matrices)",
        "repo": "Imbad0202/academic-research-skills",
        "url": "https://github.com/Imbad0202/academic-research-skills",
        "detect_names": ["imbad-academic-writing", "imbad-academic-review", "academic-writing", "academic-review"],
        "stages": "LaTeX Drafting, Crossref Bib Audit, Point-by-Point Rebuttal",
    },
    {
        "tier": 1,
        "id": "anthropic-doc-skills",
        "name": "Anthropic Document Skills (pdf & docx)",
        "repo": "anthropics/skills",
        "url": "https://github.com/anthropics/skills",
        "detect_names": ["pdf", "docx"],
        "stages": "PDF Visual Page Inspection, Cover Letter / Highlights OOXML Editing",
    },
    {
        "tier": 1,
        "id": "humanizer",
        "name": "Humanizer (Natural Academic & Multilingual Prose Voice)",
        "repo": "blader/humanizer",
        "url": "https://github.com/blader/humanizer",
        "detect_names": ["humanizer", "academic-humanizer", "humanizer-zh"],
        "stages": "Final Prose Rhythm & Anti-Slop Polish (Preserving Facts & Scope)",
    },
    {
        "tier": 2,
        "id": "nature-figure-skill",
        "name": "Nature Figure Skill (Multi-Panel Visual Hierarchy & Layout)",
        "repo": "jing1312/nature-figure-skill",
        "url": "https://github.com/jing1312/nature-figure-skill",
        "detect_names": ["nature-figure-skill", "nature-figure-jing1312"],
        "stages": "Multi-Panel Figure Composition & Print-Width Typography",
    },
    {
        "tier": 2,
        "id": "nature-skills-suite",
        "name": "Nature Skills Suite (Summary Framing, Figure Audit & Rebuttal)",
        "repo": "Yuan1z0825/nature-skills",
        "url": "https://github.com/Yuan1z0825/nature-skills",
        "detect_names": ["nature-skills", "nature-skill-suite"],
        "stages": "High-Impact Framing, Figure Storytelling QA, Reviewer Response",
    },
    {
        "tier": 2,
        "id": "orchestra-ai-research",
        "name": "Orchestra AI Research Skills (Publication Plotting & Rigor Reviewer)",
        "repo": "Orchestra-Research/AI-Research-SKILLs",
        "url": "https://github.com/Orchestra-Research/AI-Research-SKILLs",
        "detect_names": ["orchestra-academic-plotting", "orchestra-rigor-reviewer", "AI-Research-SKILLs"],
        "stages": "Matplotlib/PGFPlots/TikZ Specs & Script-to-Table Provenance",
    },
    {
        "tier": 2,
        "id": "figgenie-diagram",
        "name": "FigGenie Paper Diagram Skill (Editable Vector Block Schematics)",
        "repo": "Sleepy-Avacado/FigGenie-paper-diagram-skill",
        "url": "https://github.com/Sleepy-Avacado/FigGenie-paper-diagram-skill",
        "detect_names": ["figgenie-and-redraw", "FigGenie-paper-diagram-skill", "figgenie"],
        "stages": "Collision-Free SVG/PDF Method & System Architecture Diagrams",
    },
    {
        "tier": 3,
        "id": "kdense-scientific-skills",
        "name": "K-Dense Scientific Agent Skills (Stats, SymPy, Critical Thinking & Peer Review)",
        "repo": "K-Dense-AI/scientific-agent-skills",
        "url": "https://github.com/K-Dense-AI/scientific-agent-skills",
        "detect_names": ["kdense-peer-review", "kdense-quant-and-sympy", "scientific-critical-thinking", "scientific-visualization"],
        "stages": "Paired Nonparametric CIs, SymPy Proofs, Confounder Detection",
    },
    {
        "tier": 3,
        "id": "scipilot-suite",
        "name": "SciPilot Writing & Figure Lint Suite",
        "repo": "Haojae/scipilot-writing-skill",
        "url": "https://github.com/Haojae/scipilot-writing-skill",
        "detect_names": ["scipilot-suite", "scipilot-writing", "scipilot-figure"],
        "stages": "Automated Prose Linting & Visualization Pitfall Checks",
    },
    {
        "tier": 3,
        "id": "wenyu-writing-skills",
        "name": "Wenyu Academic Writing & Literature Synthesis",
        "repo": "WenyuChiou/academic-writing-skills",
        "url": "https://github.com/WenyuChiou/academic-writing-skills",
        "detect_names": ["wenyu-academic-writing", "wenyu-literature-synthesis", "academic-writing-skills"],
        "stages": "Paragraph Topic-Sentence Contracts & Gap-to-Mechanism Related Work",
    },
    {
        "tier": 3,
        "id": "nobel-skill",
        "name": "Nobel First-Principles Falsification Auditor",
        "repo": "limi124/nobel-skill",
        "url": "https://github.com/limi124/nobel-skill",
        "detect_names": ["nobel-skill"],
        "stages": "Anti-Packaging & Structural Necessity Stress-Testing",
    },
]


def discover_installed_skill_names() -> set[str]:
    home = pathlib.Path.home()
    roots = [
        pathlib.Path(os.environ.get("CODEX_HOME", str(home / ".codex"))) / "skills",
        home / ".claude" / "skills",
        home / ".gemini" / "antigravity" / "skills",
        home / ".gemini" / "config" / "plugins",
    ]
    found: set[str] = set()
    for r in roots:
        if not r.is_dir():
            continue
        for p in r.rglob("SKILL.md"):
            found.add(p.parent.name.lower())
    return found


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Inspect and generate install commands for companion research skills")
    parser.add_argument("--list", action="store_true", help="List curated companion skills with local install status")
    parser.add_argument("--tier", type=int, choices=[1, 2, 3], default=0, help="Filter by tier (1=Core, 2=Figures, 3=Deep Optional; default=all)")
    parser.add_argument("--print-commands", action="store_true", help="Print copy-pasteable npx / git install commands")
    args = parser.parse_args(argv)

    print("Name matching only: verify source, declared Skill name, dependencies and license. No installation is performed.")
    installed = discover_installed_skill_names()
    selected = [c for c in COMPANIONS if args.tier == 0 or c["tier"] == args.tier]

    tier_titles = {
        1: "Tier 1 — Universal Core Pack (Recommended First)",
        2: "Tier 2 — Figures, Schematics & Visual Hierarchy Pack",
        3: "Tier 3 — Deep Quantitative, Linting & Paragraph Craft Pack (Optional)",
    }

    current_tier = None
    for item in selected:
        if item["tier"] != current_tier:
            current_tier = item["tier"]
            print(f"\n=== {tier_titles[current_tier]} ===")
        is_present = any(dn.lower() in installed for dn in item["detect_names"])
        badge = "NAME_MATCH_REVIEW_SOURCE" if is_present else "CATALOG_ENTRY"
        print(f"  [{badge}] {item['name']}")
        print(f"      Repo  : {item['url']}")
        print(f"      Value : {item['stages']}")

    if args.print_commands:
        print("\n=== Quick Install Commands (Universal `npx skills` CLI for Codex / Claude Code / Antigravity / Cursor) ===")
        for item in selected:
            print(f"npx skills add {item['repo']}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
