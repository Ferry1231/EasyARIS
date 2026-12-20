"""Shared Python 3.10+ standard-library utilities for autoresearch-skill scripts.

Zero third-party dependencies by design so every script runs out of the box in any
CLI, IDE, sandbox, or container environment.
"""

from __future__ import annotations

import datetime as _dt
import json
import os
import re
import tempfile
from pathlib import Path
from typing import Any

SCRIPTS_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPTS_DIR.parent
TEMPLATES_DIR = SKILL_DIR / "assets" / "templates"
REGISTRY_DIR = SKILL_DIR / "registry"

VALID_MODES = (
    "guided",
    "review-on-demand",
    "autonomous",
)

VALID_ENTRY_MODES = (
    "domain-driven",
    "direction-driven",
    "topic-driven",
    "idea-driven",
)

VALID_PROGRESSION_MODES = (
    "focused",
    "multi-candidate",
    "adaptive",
    "portfolio",
)


def utc_now() -> str:
    """Return an ISO-8601 UTC timestamp with second precision."""
    return _dt.datetime.now(tz=_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def atomic_write_text(path: str | Path, content: str) -> Path:
    """Atomically write UTF-8 text via a temporary sibling file and os.replace."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(
        prefix=f".{target.name}.",
        suffix=".tmp",
        dir=str(target.parent),
    )
    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(content)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp_path, target)
    except Exception:
        if tmp_path.exists():
            tmp_path.unlink(missing_ok=True)
        raise
    return target


def atomic_write_json(path: str | Path, data: Any) -> Path:
    """Atomically serialize JSON with deterministic formatting."""
    return atomic_write_text(path, json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def load_json(path: str | Path) -> Any:
    """Load UTF-8 JSON from disk."""
    return json.loads(Path(path).read_text(encoding="utf-8"))


def read_jsonl(path: str | Path) -> list[dict[str, Any]]:
    """Read newline-delimited JSON objects, ignoring blank lines."""
    p = Path(path)
    if not p.exists():
        return []
    items: list[dict[str, Any]] = []
    for idx, raw in enumerate(p.read_text(encoding="utf-8").splitlines(), start=1):
        line = raw.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"{p}:{idx}: invalid JSONL record: {exc}") from exc
        if not isinstance(obj, dict):
            raise ValueError(f"{p}:{idx}: expected JSON object per line")
        items.append(obj)
    return items


def write_jsonl_atomic(path: str | Path, records: list[dict[str, Any]]) -> Path:
    """Atomically rewrite a JSONL file."""
    lines = [json.dumps(r, ensure_ascii=False) for r in records]
    body = ("\n".join(lines) + "\n") if lines else ""
    return atomic_write_text(path, body)


def append_jsonl(path: str | Path, record: dict[str, Any]) -> Path:
    """Append a single JSON object as one line to a JSONL log."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    line = json.dumps(record, ensure_ascii=False) + "\n"
    with target.open("a", encoding="utf-8", newline="\n") as fh:
        fh.write(line)
        fh.flush()
        os.fsync(fh.fileno())
    return target


LAYOUT_VERSION_STANDARD = "2.0"
LAYOUT_VERSION_LEGACY = "1.0"

LAYOUT_PATHS_V2: dict[str, str] = {
    "state": ".autoresearch/state.json",
    "events": ".autoresearch/events.jsonl",
    "environment": ".autoresearch/environment.json",
    "custom_registry": ".autoresearch/custom_registry",
    "scratch": ".autoresearch/scratch",
    "config": "research.yaml",
    "readme": "README.md",
    "manuscript": "manuscript",
    "manuscript_figures": "manuscript/figures",
    "manuscript_tables": "manuscript/tables",
    "src": "src",
    "proofs": "proofs",
    "experiments": "experiments",
    "experiment_specs": "experiments/specs",
    "runs": "experiments/runs",
    "process": "process",
    "literature": "process/literature",
    "topics": "process/planning/topics",
    "tracks": "process/planning/tracks",
    "plans": "process/planning/plans",
    "claims": "process/verification/claims",
    "decisions": "process/verification/decisions",
    "evidence": "process/verification/evidence",
    "reviews": "process/review/reviews",
    "revisions": "process/review/revisions",
    "handoffs": "process/review/handoffs",
    "checkpoints": "process/checkpoints",
    "release": "release",
}

LAYOUT_PATHS_V1: dict[str, str] = {
    "state": "state.json",
    "events": "events.jsonl",
    "environment": "environment_capabilities.json",
    "custom_registry": ".autoresearch/custom_registry",
    "scratch": ".ar_tmp",
    "config": "research.yaml",
    "readme": "README.md",
    "manuscript": "manuscript",
    "manuscript_figures": "manuscript/figures",
    "manuscript_tables": "manuscript/tables",
    "src": "src",
    "proofs": "proofs",
    "experiments": "experiments",
    "experiment_specs": "experiments",
    "runs": "runs",
    "process": ".",
    "literature": "literature",
    "topics": "topics",
    "tracks": "tracks",
    "plans": "plans",
    "claims": "claims",
    "decisions": "decisions",
    "evidence": "evidence",
    "reviews": "reviews",
    "revisions": "revisions",
    "handoffs": "handoffs",
    "checkpoints": "checkpoints",
    "release": "release",
}

STANDARD_ROOT_DIRS = frozenset(
    {
        "manuscript",
        "src",
        "experiments",
        "proofs",
        "process",
        "release",
        ".autoresearch",
        ".venv",
        ".git",
    }
)

STANDARD_ROOT_FILES = frozenset(
    {
        "README.md",
        "research.yaml",
        ".gitignore",
        "LICENSE",
        "requirements.txt",
        "pyproject.toml",
    }
)


def detect_workspace_layout(workspace: str | Path) -> str:
    """Detect whether a workspace uses standardized layout v2.0 or legacy flat layout v1.0."""
    ws = Path(workspace)
    if (ws / ".autoresearch" / "state.json").is_file():
        return LAYOUT_VERSION_STANDARD
    if (ws / "state.json").is_file():
        return LAYOUT_VERSION_LEGACY
    if (ws / "process").is_dir():
        return LAYOUT_VERSION_STANDARD
    if (ws / "claims").is_dir() or (ws / "reviews").is_dir() or (ws / "literature").is_dir():
        return LAYOUT_VERSION_LEGACY
    return LAYOUT_VERSION_STANDARD


def ws_rel(workspace: str | Path, key: str, *, layout: str | None = None) -> str:
    """Return the workspace-relative POSIX path for a logical artifact key."""
    ver = layout or detect_workspace_layout(workspace)
    table = LAYOUT_PATHS_V2 if ver == LAYOUT_VERSION_STANDARD else LAYOUT_PATHS_V1
    if key not in table:
        raise KeyError(f"Unknown workspace path key: {key!r}")
    return table[key]


def ws_path(workspace: str | Path, key: str, *, layout: str | None = None) -> Path:
    """Resolve the absolute Path for a logical workspace key (supports both v2.0 and legacy v1.0)."""
    ws = Path(workspace)
    rel = ws_rel(ws, key, layout=layout)
    return ws if rel == "." else (ws / rel)


def has_workspace_state(directory: str | Path) -> bool:
    """Return True if directory is an initialized v2.0 or legacy v1.0 EasyARIS workspace."""
    d = Path(directory)
    return (d / ".autoresearch" / "state.json").is_file() or (d / "state.json").is_file()


def append_event(workspace: str | Path, event_type: str, payload: dict[str, Any]) -> dict[str, Any]:
    """Append a structured audit event to the workspace event log (v2 .autoresearch/events.jsonl or v1 events.jsonl)."""
    ws = Path(workspace)
    record = {
        "timestamp": utc_now(),
        "event_type": event_type,
        "payload": payload,
    }
    append_jsonl(ws_path(ws, "events"), record)
    return record


def resolve_workspace(
    explicit: str | Path | None = None,
    *,
    require_existing: bool = True,
) -> Path:
    """Resolve target workspace from explicit arg, EASYARIS_WORKSPACE env var, or nearest parent state.json."""
    if explicit is not None and str(explicit).strip():
        return Path(explicit).expanduser().resolve()

    env_ws = os.environ.get("EASYARIS_WORKSPACE", "").strip()
    if env_ws:
        return Path(env_ws).expanduser().resolve()

    cur = Path.cwd().resolve()
    for _ in range(10):
        if has_workspace_state(cur):
            return cur
        if cur.parent == cur:
            break
        cur = cur.parent

    if require_existing:
        raise FileNotFoundError(
            "No EasyARIS workspace (.autoresearch/state.json or state.json) found in the current or parent directory. "
            "Pass -w <workspace> or set EASYARIS_WORKSPACE."
        )
    return Path.cwd().resolve()


# ---------------------------------------------------------------------------
# Lightweight stdlib YAML-subset parser and serializer (no PyYAML required)
# Supports nested dicts, string/scalar lists, inline JSON lists/dicts,
# quoted strings, ints, floats, booleans, nulls, and # comments.
# ---------------------------------------------------------------------------

def _strip_yaml_comment(line: str) -> str:
    in_single = False
    in_double = False
    for i, ch in enumerate(line):
        if ch == "'" and not in_double:
            in_single = not in_single
        elif ch == '"' and not in_single:
            in_double = not in_double
        elif ch == "#" and not in_single and not in_double:
            if i == 0 or line[i - 1].isspace():
                return line[:i].rstrip()
    return line.rstrip()


def _parse_yaml_scalar(raw: str) -> Any:
    val = raw.strip()
    if val == "" or val in ("null", "Null", "NULL", "~"):
        return None
    if val in ("true", "True", "TRUE"):
        return True
    if val in ("false", "False", "FALSE"):
        return False
    if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
        if val.startswith('"'):
            try:
                return json.loads(val)
            except json.JSONDecodeError:
                return val[1:-1]
        return val[1:-1]
    if (val.startswith("[") and val.endswith("]")) or (val.startswith("{") and val.endswith("}")):
        try:
            return json.loads(val)
        except json.JSONDecodeError:
            # Handle unquoted simple YAML inline list [a, b, c]
            if val.startswith("[") and val.endswith("]"):
                inner = val[1:-1].strip()
                if not inner:
                    return []
                return [_parse_yaml_scalar(part) for part in inner.split(",")]
            return val
    if re.fullmatch(r"-?[0-9]+", val):
        return int(val)
    if re.fullmatch(r"-?[0-9]+\.[0-9]+([eE][+-]?[0-9]+)?", val):
        return float(val)
    return val


def parse_simple_yaml(text: str) -> dict[str, Any]:
    """Parse a clean subset of YAML (mappings + lists + scalars) into a Python dict."""
    lines: list[tuple[int, str]] = []
    for raw in text.splitlines():
        cleaned = _strip_yaml_comment(raw)
        if not cleaned.strip() or cleaned.strip() in ("---", "..."):
            continue
        indent = len(cleaned) - len(cleaned.lstrip(" "))
        lines.append((indent, cleaned.strip()))

    if not lines:
        return {}

    def parse_block(idx: int, min_indent: int) -> tuple[Any, int]:
        if idx >= len(lines):
            return {}, idx
        first_indent, first_content = lines[idx]
        if first_content.startswith("- "):
            arr: list[Any] = []
            while idx < len(lines):
                ind, content = lines[idx]
                if ind < min_indent or ind != first_indent or not content.startswith("- "):
                    break
                item_str = content[2:].strip()
                idx += 1
                if item_str == "":
                    if idx < len(lines) and lines[idx][0] > ind:
                        sub, idx = parse_block(idx, lines[idx][0])
                        arr.append(sub)
                    else:
                        arr.append(None)
                elif ":" in item_str and not (item_str.startswith('"') or item_str.startswith("'")):
                    k, v = item_str.split(":", 1)
                    obj: dict[str, Any] = {k.strip(): _parse_yaml_scalar(v) if v.strip() else None}
                    if idx < len(lines) and lines[idx][0] > ind:
                        extra, idx = parse_block(idx, lines[idx][0])
                        if isinstance(extra, dict):
                            obj.update(extra)
                    arr.append(obj)
                else:
                    arr.append(_parse_yaml_scalar(item_str))
            return arr, idx

        mapping: dict[str, Any] = {}
        while idx < len(lines):
            ind, content = lines[idx]
            if ind < min_indent or ind != first_indent:
                break
            if content.startswith("- "):
                break
            if ":" not in content:
                raise ValueError(f"Invalid YAML line (missing ':'): {content!r}")
            key, rest = content.split(":", 1)
            key = key.strip().strip('"').strip("'")
            rest = rest.strip()
            idx += 1
            if rest == "":
                if idx < len(lines) and lines[idx][0] > ind:
                    sub, idx = parse_block(idx, lines[idx][0])
                    mapping[key] = sub
                else:
                    mapping[key] = None
            else:
                mapping[key] = _parse_yaml_scalar(rest)
        return mapping, idx

    result, _ = parse_block(0, lines[0][0])
    if not isinstance(result, dict):
        raise ValueError("Top-level YAML document must be a mapping")
    return result


def _format_yaml_scalar(value: Any) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)):
        return str(value)
    return json.dumps(str(value), ensure_ascii=False)


def dump_simple_yaml(data: dict[str, Any], indent: int = 0) -> str:
    """Serialize a nested dict/list structure into clean YAML."""
    lines: list[str] = []
    prefix = " " * indent
    for key, value in data.items():
        if isinstance(value, dict):
            if not value:
                lines.append(f"{prefix}{key}: {{}}")
            else:
                lines.append(f"{prefix}{key}:")
                lines.append(dump_simple_yaml(value, indent + 2).rstrip("\n"))
        elif isinstance(value, list):
            if not value:
                lines.append(f"{prefix}{key}: []")
            else:
                lines.append(f"{prefix}{key}:")
                for item in value:
                    if isinstance(item, dict):
                        items = list(item.items())
                        if not items:
                            lines.append(f"{prefix}  - {{}}")
                        else:
                            k0, v0 = items[0]
                            lines.append(f"{prefix}  - {k0}: {_format_yaml_scalar(v0)}")
                            for k, v in items[1:]:
                                lines.append(f"{prefix}    {k}: {_format_yaml_scalar(v)}")
                    else:
                        lines.append(f"{prefix}  - {_format_yaml_scalar(item)}")
        else:
            lines.append(f"{prefix}{key}: {_format_yaml_scalar(value)}")
    return "\n".join(lines) + "\n"


def load_yaml_file(path: str | Path) -> dict[str, Any]:
    return parse_simple_yaml(Path(path).read_text(encoding="utf-8"))
