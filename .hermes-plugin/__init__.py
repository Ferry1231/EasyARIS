"""Hermes Agent native plugin bootstrap for EasyARIS AutoResearch."""

from __future__ import annotations

import os
import re
from pathlib import Path

BOOTSTRAP_MARKER = "easyaris:autoresearch bootstrap for hermes"


def _skills_dir() -> Path:
    """Locate the bundled skills/ directory across git-clone or flattened layouts."""
    here = Path(__file__).resolve().parent
    candidates = (
        (here.parent / "skills").resolve(),
        (here / "skills").resolve(),
    )
    for cand in candidates:
        if (cand / "autoresearch" / "SKILL.md").is_file():
            return cand
    raise RuntimeError(
        "autoresearch Hermes plugin: cannot locate skills/autoresearch/SKILL.md "
        f"(checked {candidates}). Reinstall with `hermes plugins install Ferry1231/EasyARIS --enable`."
    )


def _strip_frontmatter(content: str) -> str:
    match = re.match(r"^---\r?\n[\s\S]*?\r?\n---\r?\n([\s\S]*)$", content)
    return (match.group(1) if match else content).strip()


def _frontmatter_value(content: str, key: str) -> str:
    match = re.match(r"^---\r?\n([\s\S]*?)\r?\n---\r?\n", content)
    if not match:
        return ""
    for line in match.group(1).splitlines():
        name, sep, value = line.partition(":")
        if sep and name.strip() == key:
            return value.strip().strip("\"'")
    return ""


def _build_bootstrap(skills_dir: Path) -> str:
    skill_md = skills_dir / "autoresearch" / "SKILL.md"
    body = _strip_frontmatter(skill_md.read_text(encoding="utf-8"))
    return (
        f"{BOOTSTRAP_MARKER}\n\n"
        f"The EasyARIS `autoresearch` skill is installed at `{skills_dir / 'autoresearch'}`.\n"
        "Load only the single active domain guide and venue guide recorded in `state.json` on demand.\n\n"
        f"{body}\n"
    )


def register(ctx) -> None:
    """Register EasyARIS skills with Hermes using pathlib.Path as required by Hermes."""
    skills_dir = _skills_dir()
    bootstrap = _build_bootstrap(skills_dir)

    for entry in sorted(os.listdir(skills_dir)):
        skill_md = skills_dir / entry / "SKILL.md"
        if skill_md.is_file():
            raw = skill_md.read_text(encoding="utf-8")
            description = _frontmatter_value(raw, "description")
            ctx.register_skill(entry, Path(skill_md), description=description)

    def pre_llm_call(
        session_id=None,
        user_message=None,
        conversation_history=None,
        is_first_turn=None,
        model=None,
        platform=None,
        **kwargs,
    ):
        if is_first_turn and platform != "subagent":
            return {"context": bootstrap}
        return None

    ctx.register_hook("pre_llm_call", pre_llm_call)
