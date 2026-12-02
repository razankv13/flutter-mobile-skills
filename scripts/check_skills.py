#!/usr/bin/env python3
"""Validate plugin manifests and SKILL.md frontmatter. Exit 1 on any problem."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARKETPLACES = [".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json"]
problems = []


def fail(where, reason):
    problems.append(f"FAIL {where}: {reason}")


def load_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as err:
        fail(path.relative_to(ROOT).as_posix(), f"invalid JSON ({err})")
        return None


def frontmatter(text):
    match = re.match(r"---\r?\n(.*?)\r?\n---", text, re.S)
    return match.group(1) if match else None


def field(block, key, indent=""):
    match = re.search(rf"^{indent}{key}:[ \t]*(.*)$", block, re.M)
    return match.group(1).strip() if match else None


plugin_dirs = sorted(p for p in (ROOT / "plugins").iterdir() if p.is_dir())

# Claude Directory accepts only these file types from unverified publishers.
ALLOWED_SUFFIXES = {".md", ".txt", ".json", ".yaml", ".yml", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico"}
for path in sorted((ROOT / "plugins").rglob("*")):
    if path.is_file() and path.suffix.lower() not in ALLOWED_SUFFIXES:
        fail(path.relative_to(ROOT).as_posix(), "file type not accepted by the Claude Directory (use Markdown, JSON, YAML, or an image)")

for plugin in plugin_dirs:
    rel = plugin.relative_to(ROOT).as_posix()
    versions = set()
    for manifest in (".claude-plugin/plugin.json", ".codex-plugin/plugin.json"):
        data = load_json(plugin / manifest)
        if data is None:
            continue
        if data.get("name") != plugin.name:
            fail(f"{rel}/{manifest}", "name does not match folder")
        versions.add(data.get("version"))
    if None in versions:
        fail(rel, "plugin.json missing version")
    elif len(versions) > 1:
        fail(rel, "version mismatch")
    version = next(iter(versions)) if len(versions) == 1 else None

    skills = sorted((plugin / "skills").glob("*/SKILL.md"))
    if not skills:
        fail(rel, "no skills/*/SKILL.md")
    for skill in skills:
        srel = skill.relative_to(ROOT).as_posix()
        block = frontmatter(skill.read_text(encoding="utf-8"))
        if block is None:
            fail(srel, "missing frontmatter")
            continue
        if field(block, "name") != skill.parent.name:
            fail(srel, "name does not match folder")
        desc = field(block, "description") or ""
        if not (desc.startswith('"') and desc.endswith('"')):
            fail(srel, "description must be double-quoted")
        elif len(desc) - 2 > 1024:
            fail(srel, "description over 1024 characters")
        if field(block, "license") != "MIT":
            fail(srel, "license must be MIT")
        skill_version = (field(block, "version", "  ") or "").strip('"')
        if version and skill_version != version:
            fail(srel, f"metadata.version {skill_version or 'missing'} != plugin {version}")

for marketplace in MARKETPLACES:
    data = load_json(ROOT / marketplace)
    if data is None:
        continue
    entries = data.get("plugins", [])
    listed = {p.get("name") for p in entries}
    for entry in entries:
        source = entry.get("source")
        path = source.get("path") if isinstance(source, dict) else source
        if not path or not (ROOT / path / "skills").is_dir():
            fail(marketplace, f"plugin {entry.get('name')} source {path} has no skills/ folder")
    for plugin in plugin_dirs:
        if plugin.name not in listed:
            fail(marketplace, f"missing plugin {plugin.name}")

for line in problems:
    print(line)
print(f"{len(plugin_dirs)} plugins checked, {len(problems)} problems")
sys.exit(1 if problems else 0)
