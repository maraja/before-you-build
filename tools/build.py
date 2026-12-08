#!/usr/bin/env python3
"""Build the Before You Build kit.

1. Copies BUILD-BRIEF-TEMPLATE.md into the skill as references/build-brief-template.md
   (the root file is the master; edit that one).
2. Checks the skill's frontmatter (name, description, allowed keys, lengths, no angle
   brackets, folder name matches name, exactly one SKILL.md, every referenced file exists).
3. Lints every kit file for em dashes, en dashes and banned words.
4. Writes dist/before-you-build-skill.zip (folder at the root, for claude.ai upload)
   and dist/before-you-build-kit.zip (everything, with the README pictures in assets/, for the download page).

Run from anywhere:  python3 tools/build.py
"""
import re
import shutil
import sys
import zipfile
from pathlib import Path

import yaml

KIT = Path(__file__).resolve().parent.parent
SKILL = KIT / "skill" / "before-you-build"
DIST = KIT / "dist"
KIT_FILES = ["README.md", "PLAYBOOK.md", "PROMPT.md", "BUILD-BRIEF-TEMPLATE.md"]
BANNED = ["leverage", "delve", "unlock", "robust", "journey", "landscape", "realm",
          "game-changer", "tapestry", "nuanced", "multifaceted", "foster", "seamless",
          "pivotal", "crucial"]
FIXED_TIME = (2026, 12, 8, 0, 0, 0)


def fail(msg):
    print(f"FAIL: {msg}")
    sys.exit(1)


def check_skill():
    md = SKILL / "SKILL.md"
    text = md.read_text()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not m:
        fail("SKILL.md has no frontmatter block")
    fm = yaml.safe_load(m.group(1))
    if not isinstance(fm, dict):
        fail("frontmatter is not a mapping")
    extra = set(fm) - {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}
    if extra:
        fail(f"unexpected frontmatter keys: {extra}")
    name, desc = fm.get("name"), fm.get("description")
    if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        fail(f"bad name: {name!r}")
    if name != SKILL.name:
        fail(f"name {name!r} does not match folder {SKILL.name!r}")
    if not isinstance(desc, str) or not desc.strip():
        fail("missing description")
    if len(desc) > 1024:
        fail(f"description is {len(desc)} characters (max 1024)")
    if "<" in desc or ">" in desc:
        fail("description contains angle brackets")
    skill_mds = [p for p in SKILL.rglob("SKILL.md")]
    if len(skill_mds) != 1:
        fail(f"expected exactly one SKILL.md, found {len(skill_mds)}")
    for ref in re.findall(r"`(references/[^`]+)`", text):
        if not (SKILL / ref).exists():
            fail(f"SKILL.md points at {ref}, which doesn't exist")
    body_lines = text[m.end():].count("\n")
    print(f"ok  frontmatter: name={name} description={len(desc)} chars, body {body_lines} lines")
    return name


def lint():
    files = [KIT / f for f in KIT_FILES] + sorted(SKILL.rglob("*.md"))
    problems = []
    for f in files:
        for i, line in enumerate(f.read_text().splitlines(), 1):
            if "—" in line or "–" in line:
                problems.append(f"{f.relative_to(KIT)}:{i}: dash")
            low = line.lower()
            for w in BANNED:
                if re.search(rf"\b{re.escape(w)}", low):
                    problems.append(f"{f.relative_to(KIT)}:{i}: banned word '{w}'")
    if problems:
        fail("lint\n  " + "\n  ".join(problems))
    print(f"ok  lint: {len(files)} files, no dashes or banned words")


def add(zf, path, arcname):
    info = zipfile.ZipInfo(arcname, date_time=FIXED_TIME)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o644 << 16
    zf.writestr(info, path.read_bytes())


def skill_files():
    return sorted(p for p in SKILL.rglob("*") if p.is_file() and p.name != ".DS_Store")


def build_zips(name):
    DIST.mkdir(exist_ok=True)
    skill_zip = DIST / f"{name}-skill.zip"
    with zipfile.ZipFile(skill_zip, "w") as zf:
        for p in skill_files():
            add(zf, p, f"{name}/{p.relative_to(SKILL).as_posix()}")
    kit_zip = DIST / f"{name}-kit.zip"
    root = f"{name}-kit"
    with zipfile.ZipFile(kit_zip, "w") as zf:
        for f in KIT_FILES:
            add(zf, KIT / f, f"{root}/{f}")
        add(zf, skill_zip, f"{root}/{skill_zip.name}")
        for p in sorted((KIT / "assets").glob("*")):
            if p.is_file() and p.name != ".DS_Store":
                add(zf, p, f"{root}/assets/{p.name}")
        for p in skill_files():
            add(zf, p, f"{root}/skill/{name}/{p.relative_to(SKILL).as_posix()}")
    for z in (skill_zip, kit_zip):
        with zipfile.ZipFile(z) as zf:
            names = zf.namelist()
        print(f"ok  {z.relative_to(KIT)}: {len(names)} files, {z.stat().st_size // 1024} KB")


def main():
    shutil.copyfile(KIT / "BUILD-BRIEF-TEMPLATE.md", SKILL / "references" / "build-brief-template.md")
    name = check_skill()
    lint()
    build_zips(name)


if __name__ == "__main__":
    main()
