#!/usr/bin/env python3
"""Build the finance-100 plugin's SKILL.md files from tools/skilldata/*.py.

Each data module defines CATEGORY (str) and SKILLS (list of dicts) with keys:
  num, slug, title, desc, inputs, steps, output, checks, pitfalls, related

Run from the repository root:  python3 tools/build_skills.py
"""
from __future__ import annotations

import importlib.util
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "tools" / "skilldata"
PLUGIN = ROOT / "finance-100"
SKILLS_DIR = PLUGIN / "skills"

GUARDRAILS = """## Professional guardrails

- **Show your working.** State every assumption, source and formula so a reviewer can re-perform the work. Mark estimates as estimates.
- **Tie out.** Totals foot, subtotals cross-foot, and figures agree to the trial balance, source report or prior period before anything is called final.
- **Standards and jurisdiction.** Default to IFRS (adopted in Cambodia as CIFRS; CIFRS for SMEs for qualifying entities) and note US GAAP differences where they matter. Ask which framework, entity and jurisdiction apply when it changes the answer, and flag rates or rules that must be checked against current law.
- **Human sign-off.** Output is a draft for a qualified person to review. Do not present tax, legal or audit conclusions as final advice, and never invent data that the user did not provide. Ask for it, or use clearly labelled illustrative figures.
- **Confidentiality.** Treat financial, payroll and customer data as confidential. Do not send it to outside services unless the user asks.
- **Teaching mode.** If the user is teaching or studying, also give a short worked example with an answer key and the concept each step illustrates.
"""


def load_modules():
    sys.path.insert(0, str(DATA))
    mods = []
    for path in sorted(DATA.glob("cat_*.py")):
        spec = importlib.util.spec_from_file_location(path.stem, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mods.append(mod)
    return mods


def bullets(items):
    return "\n".join(f"- {i}" for i in items)


def numbered(items):
    return "\n".join(f"{n}. {i}" for n, i in enumerate(items, 1))


def yaml_quote(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def render(skill, category, by_slug):
    related = []
    for r in skill.get("related", []):
        other = by_slug[r]
        related.append(f"`{r}` ({other['num']:02d} · {other['title']})")
    parts = [
        "---",
        f"name: {skill['slug']}",
        f"description: {yaml_quote(skill['desc'])}",
        "---",
        "",
        f"# {skill['num']:02d} · {skill['title']}",
        "",
        f"*Category: {category}. Part of the finance-100 skill set.*",
        "",
        "## Gather first",
        "",
        "Ask only for what is missing; proceed with stated assumptions where the user prefers speed.",
        "",
        bullets(skill["inputs"]),
        "",
        "## Workflow",
        "",
        numbered(skill["steps"]),
        "",
        "## Output",
        "",
        skill["output"].strip(),
        "",
        "## Quality checks before handing over",
        "",
        bullets(skill["checks"]),
        "",
        "## Common pitfalls",
        "",
        bullets(skill["pitfalls"]),
        "",
    ]
    if related:
        parts += ["## Related skills", "", bullets(related), ""]
    parts.append(GUARDRAILS)
    return "\n".join(parts)


def validate(all_skills):
    errors = []
    nums = sorted(s["num"] for s in all_skills)
    if nums != list(range(1, 101)):
        missing = set(range(1, 101)) - set(nums)
        errors.append(f"numbers must be 1..100; missing={sorted(missing)} count={len(nums)}")
    slugs = [s["slug"] for s in all_skills]
    dupes = {s for s in slugs if slugs.count(s) > 1}
    if dupes:
        errors.append(f"duplicate slugs: {dupes}")
    known = set(slugs)
    for s in all_skills:
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", s["slug"]) or len(s["slug"]) > 64:
            errors.append(f"bad slug {s['slug']}")
        if len(s["desc"]) > 1024:
            errors.append(f"{s['slug']}: description {len(s['desc'])} chars > 1024")
        for key in ("inputs", "steps", "checks", "pitfalls"):
            if len(s.get(key, [])) < 2:
                errors.append(f"{s['slug']}: needs at least 2 {key}")
        for r in s.get("related", []):
            if r not in known:
                errors.append(f"{s['slug']}: unknown related skill {r}")
    return errors


def main():
    mods = load_modules()
    all_skills, cat_of = [], {}
    for m in mods:
        for s in m.SKILLS:
            all_skills.append(s)
            cat_of[s["slug"]] = m.CATEGORY
    errors = validate(all_skills)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        sys.exit(1)
    by_slug = {s["slug"]: s for s in all_skills}

    if SKILLS_DIR.exists():
        shutil.rmtree(SKILLS_DIR)
    for s in all_skills:
        d = SKILLS_DIR / s["slug"]
        d.mkdir(parents=True)
        (d / "SKILL.md").write_text(render(s, cat_of[s["slug"]], by_slug), encoding="utf-8")

    # Catalogue
    lines = ["# Skill catalogue", "", "| # | Skill | Category | Invoke as |", "|---|---|---|---|"]
    for s in sorted(all_skills, key=lambda x: x["num"]):
        lines.append(
            f"| {s['num']:02d} | [{s['title']}](skills/{s['slug']}/SKILL.md) | {cat_of[s['slug']]} | `/finance-100:{s['slug']}` |"
        )
    (PLUGIN / "CATALOGUE.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"built {len(all_skills)} skills into {SKILLS_DIR.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
