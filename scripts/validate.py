#!/usr/bin/env python3
"""Validate the repository: skill spec compliance, links, bundle freshness, secrets.

Standard library only. Usage:
    python3 scripts/validate.py            # validate
    python3 scripts/validate.py --bundle   # regenerate dist/ bundle, then validate
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
DIST = ROOT / "dist" / "ai-prompt-master.md"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
ALLOWED_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
MAX_SKILL_LINES = 500
SECRET_PATTERNS = [
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"sk-ant-[A-Za-z0-9_-]{20,}"),
    re.compile(r"ghp_[A-Za-z0-9]{30,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{30,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"AIza[0-9A-Za-z_-]{35}"),
    re.compile(r"xox[abpr]-[A-Za-z0-9-]{10,}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
]

errors: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def parse_frontmatter(text: str) -> tuple[dict, str]:
    """Minimal YAML frontmatter parser: top-level scalars and one-level maps."""
    if not text.startswith("---\n"):
        raise ValueError("missing opening '---'")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError("missing closing '---'")
    block, body = text[4:end], text[end + 5 :]
    data: dict = {}
    current_map: str | None = None
    for raw in block.splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if raw.startswith((" ", "\t")):
            if current_map is None:
                raise ValueError(f"unexpected indentation: {raw!r}")
            k, _, v = raw.strip().partition(":")
            data[current_map][k.strip()] = v.strip().strip('"').strip("'")
            continue
        k, sep, v = raw.partition(":")
        if not sep:
            raise ValueError(f"invalid line: {raw!r}")
        k, v = k.strip(), v.strip()
        if v == "":
            data[k] = {}
            current_map = k
        else:
            data[k] = v.strip('"').strip("'")
            current_map = None
    return data, body


def check_skill(skill_dir: Path) -> None:
    rel = skill_dir.relative_to(ROOT)
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        err(f"{rel}: missing SKILL.md")
        return
    text = skill_md.read_text(encoding="utf-8")
    try:
        fm, body = parse_frontmatter(text)
    except ValueError as e:
        err(f"{rel}/SKILL.md: frontmatter {e}")
        return

    name = fm.get("name", "")
    if not (1 <= len(name) <= 64 and NAME_RE.match(name)):
        err(f"{rel}: name {name!r} must be 1-64 chars of lowercase letters, digits, single hyphens")
    if name != skill_dir.name:
        err(f"{rel}: name {name!r} must match directory name {skill_dir.name!r}")
    desc = fm.get("description", "")
    if not (1 <= len(desc) <= 1024):
        err(f"{rel}: description must be 1-1024 chars (got {len(desc)})")
    if "<" in desc or ">" in desc:
        err(f"{rel}: description must not contain angle brackets")
    comp = fm.get("compatibility")
    if comp is not None and not (1 <= len(comp) <= 500):
        err(f"{rel}: compatibility must be 1-500 chars")
    if "metadata" in fm and not isinstance(fm["metadata"], dict):
        err(f"{rel}: metadata must be a map of string keys to string values")
    extra = set(fm) - ALLOWED_KEYS
    if extra:
        err(f"{rel}: non-standard frontmatter keys {sorted(extra)} reduce portability")

    lines = text.count("\n") + 1
    if lines > MAX_SKILL_LINES:
        err(f"{rel}/SKILL.md: {lines} lines; keep under {MAX_SKILL_LINES} and move detail to references/")

    # Every file in references/ should be reachable from SKILL.md (progressive disclosure).
    for ref in sorted((skill_dir / "references").glob("*.md")):
        if f"references/{ref.name}" not in body:
            err(f"{rel}: {ref.name} is not referenced from SKILL.md")


LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
FENCE_RE = re.compile(r"^(`{3,}|~{3,})")


def strip_code(text: str) -> str:
    """Drop fenced code blocks and inline code so example links aren't checked."""
    out, fence = [], None
    for line in text.splitlines():
        m = FENCE_RE.match(line.lstrip())
        if m:
            marker = m.group(1)
            if fence is None:
                fence = marker
            elif marker[0] == fence[0] and len(marker) >= len(fence) and line.strip() == marker:
                fence = None
            continue
        if fence is None:
            out.append(re.sub(r"`[^`]*`", "", line))
    return "\n".join(out)


def check_links() -> None:
    for md in sorted(ROOT.rglob("*.md")):
        if any(p in {".git", "node_modules"} for p in md.parts) or md == DIST:
            continue
        for target in LINK_RE.findall(strip_code(md.read_text(encoding="utf-8"))):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path = target.split("#", 1)[0]
            if path and not (md.parent / path).exists():
                err(f"{md.relative_to(ROOT)}: broken link -> {target}")


def check_secrets() -> None:
    for f in sorted(ROOT.rglob("*")):
        if not f.is_file() or ".git" in f.parts:
            continue
        try:
            text = f.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for pat in SECRET_PATTERNS:
            if pat.search(text):
                err(f"{f.relative_to(ROOT)}: possible secret matching {pat.pattern!r}")


def build_bundle() -> str:
    """Single-file version of the skill for chat apps and agents without skill support."""
    skill = SKILLS / "ai-prompt-master"
    _, body = parse_frontmatter((skill / "SKILL.md").read_text(encoding="utf-8"))
    parts = [
        "<!-- GENERATED by scripts/validate.py --bundle from skills/ai-prompt-master/. Do not edit by hand. -->\n",
        body.strip(),
    ]
    for ref in sorted((skill / "references").glob("*.md")):
        parts.append(f"\n\n---\n\n<!-- references/{ref.name} -->\n\n" + ref.read_text(encoding="utf-8").strip())
    text = "\n".join(parts) + "\n"
    # Links between skill files become plain text inside a single file.
    return re.sub(r"\[([^\]]+)\]\(references/[^)]+\)", r"`\1`", text)


def main() -> int:
    if "--bundle" in sys.argv:
        DIST.parent.mkdir(exist_ok=True)
        DIST.write_text(build_bundle(), encoding="utf-8")
        print(f"wrote {DIST.relative_to(ROOT)}")

    skill_dirs = [d for d in sorted(SKILLS.iterdir()) if d.is_dir()]
    if not skill_dirs:
        err("no skills found under skills/")
    for d in skill_dirs:
        check_skill(d)
    check_links()
    check_secrets()
    if not DIST.is_file() or DIST.read_text(encoding="utf-8") != build_bundle():
        err("dist/ai-prompt-master.md is stale; run: python3 scripts/validate.py --bundle")

    if errors:
        print("Validation failed:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"OK: {len(skill_dirs)} skill(s), links, bundle, and secret scan passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
