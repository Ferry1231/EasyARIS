#!/usr/bin/env python3
"""Conference/journal LaTeX template binder, validator, and layout-matched fallback scaffolder.

Supports:
  1. Local ZIP archive, local directory, or local .tex/.cls/.sty file -> applied automatically
     into <workspace>/manuscript/ with Zip-Slip path traversal protection.
  2. Remote URL (http:// or https://) -> requires explicit `--allow-network` consent flag
     (returns `status: "confirmation_required"` otherwise so the agent asks the user once).
  3. Named venue / LaTeX class (e.g. NeurIPS, ICML, IEEEtran, acmart, revtex4-2, elsarticle) ->
     checks local TeX installation via `kpsewhich`; if available, scaffolds a clean main.tex using
     that class; otherwise scaffolds an immediately compilable layout-matched starter (single vs.
     two-column + page limit) and surfaces an optional confirmation-gated download suggestion.

Python 3.10+ standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from _common import (  # noqa: E402
    append_event,
    atomic_write_json,
    atomic_write_text,
    has_workspace_state,
    load_json,
    utc_now,
    ws_path,
)
from catalog_manager import load_catalog  # noqa: E402

MAX_DOWNLOAD_BYTES = 25 * 1024 * 1024  # 25 MB hard cap for remote templates

# Known system-shipped or standard venue class hints:
# maps normalized venue/template keyword -> (class_name, class_options, column_layout, notes)
KNOWN_CLASS_PROFILES: dict[str, tuple[str, str, str, str]] = {
    "ieee": ("IEEEtran", "conference", "two", "Standard IEEEtran two-column conference layout"),
    "ieeetran": ("IEEEtran", "journal", "two", "Standard IEEEtran two-column journal layout"),
    "cvpr": ("IEEEtran", "conference", "two", "Two-column vision conference fallback (provide official CVPR kit for camera-ready)"),
    "iccv": ("IEEEtran", "conference", "two", "Two-column vision conference fallback (provide official ICCV kit for camera-ready)"),
    "icra": ("IEEEtran", "conference", "two", "IEEE Robotics conference two-column layout"),
    "ieee-tac": ("IEEEtran", "journal", "two", "IEEE Transactions on Automatic Control layout"),
    "ieee-tit": ("IEEEtran", "journal", "two", "IEEE Transactions on Information Theory layout"),
    "ieee-sp": ("IEEEtran", "conference", "two", "IEEE Symposium on Security and Privacy layout"),
    "ieee-tmc": ("IEEEtran", "journal", "two", "IEEE Transactions two-column layout"),
    "acm": ("acmart", "sigconf", "two", "ACM SIGCONF two-column conference layout"),
    "acmart": ("acmart", "sigconf", "two", "ACM acmart conference layout"),
    "sigmod": ("acmart", "sigconf", "two", "ACM SIGMOD layout"),
    "siggraph": ("acmart", "sigconf", "two", "ACM SIGGRAPH layout"),
    "popl": ("acmart", "acmsmall", "single", "ACM PACMPL single-column journal layout"),
    "pldi": ("acmart", "acmsmall", "single", "ACM PACMPL single-column journal layout"),
    "stoc": ("acmart", "sigconf", "two", "ACM STOC layout"),
    "ccs": ("acmart", "sigconf", "two", "ACM CCS layout"),
    "acm-ec": ("acmart", "sigconf", "two", "ACM EC layout"),
    "prl": ("revtex4-2", "aps,prl,twocolumn,superscriptaddress", "two", "APS Physical Review Letters layout"),
    "prd": ("revtex4-2", "aps,prd,twocolumn,superscriptaddress", "two", "APS Physical Review D layout"),
    "revtex": ("revtex4-2", "aps,prl,twocolumn", "two", "APS REVTeX 4.2 layout"),
    "elsarticle": ("elsarticle", "preprint,11pt", "single", "Elsevier elsarticle layout"),
    "llncs": ("llncs", "", "single", "Springer LNCS layout"),
    "crypto": ("llncs", "", "single", "IACR/Springer LNCS layout"),
    "cav": ("llncs", "", "single", "Springer LNCS layout"),
    "eccv": ("llncs", "", "single", "Springer LNCS layout"),
    "neurips": ("article", "10pt", "single", "Single-column NeurIPS-proportioned fallback (supply official neurips_YYYY.sty when ready)"),
    "iclr": ("article", "10pt", "single", "Single-column ICLR-proportioned fallback (supply official iclrYYYY_conference.sty when ready)"),
    "jmlr": ("article", "11pt", "single", "Single-column JMLR-proportioned fallback (supply jmlr2e.sty when ready)"),
    "icml": ("article", "10pt,twocolumn", "two", "Two-column ICML-proportioned fallback (supply official icmlYYYY.sty when ready)"),
    "aaai": ("article", "10pt,twocolumn", "two", "Two-column AAAI-proportioned fallback (supply official aaaiYYYY.sty when ready)"),
    "acl": ("article", "11pt,twocolumn", "two", "Two-column ACL-proportioned fallback (supply official acl.sty when ready)"),
    "emnlp": ("article", "11pt,twocolumn", "two", "Two-column EMNLP-proportioned fallback (supply official acl.sty when ready)"),
    "osdi": ("article", "10pt,twocolumn", "two", "Two-column USENIX OSDI-proportioned fallback (supply usenix.sty when ready)"),
    "nsdi": ("article", "10pt,twocolumn", "two", "Two-column USENIX NSDI-proportioned fallback (supply usenix.sty when ready)"),
    "sosp": ("acmart", "sigconf", "two", "Two-column ACM SOSP layout"),
    "isca": ("acmart", "sigconf", "two", "Two-column ACM/IEEE ISCA layout"),
    "micro": ("IEEEtran", "conference", "two", "Two-column IEEE/ACM MICRO layout"),
    "rss": ("IEEEtran", "conference", "two", "Two-column RSS-proportioned fallback"),
}

TWO_COLUMN_HINTS = {
    "icml",
    "cvpr",
    "iccv",
    "aaai",
    "acl",
    "emnlp",
    "osdi",
    "nsdi",
    "sosp",
    "sigmod",
    "siggraph",
    "isca",
    "micro",
    "icra",
    "rss",
    "prl",
    "prd",
    "ieee",
    "ieeetran",
    "acm",
    "acmart",
    "ccs",
    "stoc",
}

MACROS_STARTER = """% Locked notation macros for EasyARIS manuscript (Unit 0)
% Define every domain symbol once here; avoid symbol overloading.
\\newcommand{\\R}{\\mathbb{R}}
\\newcommand{\\E}{\\mathbb{E}}
\\newcommand{\\Prob}{\\mathbb{P}}
\\newcommand{\\norm}[1]{\\left\\|#1\\right\\|}
"""

BIB_STARTER = """% Verified bibliography ledger export (populate only from literature/ledger.jsonl)
"""


def _kpsewhich(filename: str) -> str | None:
    kpse = shutil.which("kpsewhich")
    if not kpse:
        return None
    try:
        proc = subprocess.run(
            [kpse, filename],
            capture_output=True,
            text=True,
            timeout=4.0,
            check=False,
        )
        out = (proc.stdout or "").strip()
        if proc.returncode == 0 and out:
            return out.splitlines()[0].strip()
    except (OSError, subprocess.TimeoutExpired):
        return None
    return None


def _normalize_key(raw: str) -> str:
    return re.sub(r"[^a-z0-9-]+", "", raw.lower().replace("_", "-").replace(" ", "-"))


def _infer_layout_profile(
    template_name: str | None,
    venue_id: str | None,
    column_layout: str | None,
) -> tuple[str, str, str, str]:
    """Return (requested_class, options, column_layout, note)."""
    candidates = []
    if template_name:
        cleaned = re.sub(r"\.(?:cls|sty|tex|zip)$", "", template_name.strip(), flags=re.IGNORECASE)
        candidates.append(_normalize_key(cleaned))
        # Also strip trailing years like neurips2025 -> neurips
        candidates.append(re.sub(r"-?20\d{2}$", "", _normalize_key(cleaned)))
    if venue_id:
        candidates.append(_normalize_key(venue_id))
        candidates.append(re.sub(r"-?20\d{2}$", "", _normalize_key(venue_id)))

    for cand in candidates:
        if cand in KNOWN_CLASS_PROFILES:
            cls_name, opts, col, note = KNOWN_CLASS_PROFILES[cand]
            if column_layout in ("single", "two"):
                col = column_layout
            return cls_name, opts, col, note

    # Check if user explicitly asked for a custom .cls name directly (e.g. "amsart", "siamart")
    if template_name:
        bare = re.sub(r"\.(?:cls|sty)$", "", template_name.strip(), flags=re.IGNORECASE)
        if re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]{1,32}", bare) and _kpsewhich(f"{bare}.cls"):
            col = column_layout if column_layout in ("single", "two") else "single"
            return bare, "", col, f"System-installed LaTeX class {bare}.cls detected via kpsewhich"

    inferred_col = column_layout if column_layout in ("single", "two") else (
        "two" if any(c in TWO_COLUMN_HINTS for c in candidates) else "single"
    )
    opts = "10pt,twocolumn" if inferred_col == "two" else "11pt"
    return (
        "article",
        opts,
        inferred_col,
        f"Layout-matched {inferred_col}-column article fallback (supply official venue .cls/.sty when ready)",
    )


def _build_starter_main_tex(
    *,
    title: str,
    venue_label: str,
    page_limit: int,
    doc_class: str,
    class_options: str,
    column_layout: str,
    style_packages: list[str] | None = None,
    note: str = "",
) -> str:
    opt_str = f"[{class_options}]" if class_options else ""
    geometry_line = ""
    if doc_class == "article":
        if column_layout == "two":
            geometry_line = "\\usepackage[margin=0.75in,columnsep=0.25in]{geometry}\n"
        else:
            geometry_line = "\\usepackage[margin=1in]{geometry}\n"
    extra_sty_lines = "".join(f"\\usepackage{{{sty}}}\n" for sty in (style_packages or []))
    note_comment = f"% Template note: {note}\n" if note else ""
    return (
        f"% EasyARIS manuscript scaffold — target venue: {venue_label} (page limit: {page_limit})\n"
        f"{note_comment}"
        f"\\documentclass{opt_str}{{{doc_class}}}\n"
        f"{geometry_line}"
        f"\\usepackage[utf8]{{inputenc}}\n"
        f"\\usepackage[T1]{{fontenc}}\n"
        f"\\usepackage{{amsmath,amssymb,amsthm}}\n"
        f"\\usepackage{{booktabs,graphicx,hyperref}}\n"
        f"\\usepackage{{microtype}}\n"
        f"\\usepackage[section]{{placeins}}\n"
        f"{extra_sty_lines}"
        f"\\input{{macros}}\n"
        f"\\clubpenalty=10000\n"
        f"\\widowpenalty=10000\n"
        f"\\displaywidowpenalty=10000\n\n"
        f"\\title{{{title}}}\n"
        f"\\author{{Anonymous Authors}}\n"
        f"\\date{{}}\n\n"
        f"\\begin{{document}}\n"
        f"\\maketitle\n\n"
        f"\\begin{{abstract}}\n"
        f"% Write LAST (Unit 3.7) strictly from verified claims in claims/ledger.jsonl.\n"
        f"\\end{{abstract}}\n\n"
        f"\\section{{Introduction}}\n"
        f"% Draft in Unit 3.6 after problem, results, and experiments are verified.\n\n"
        f"\\section{{Problem Formulation and Method}}\n"
        f"% Draft in Unit 3.1 using symbols locked in macros.tex.\n\n"
        f"\\section{{Main Results}}\n"
        f"% Draft in Unit 3.2 verbatim from audited appendix proofs.\n\n"
        f"\\section{{Experiments and Analysis}}\n"
        f"% Draft in Unit 3.3 strictly from recorded runs/<run-id>/ outputs.\n\n"
        f"\\section{{Related Work}}\n"
        f"% Draft in Unit 3.4 citing only verified entries in literature/ledger.jsonl.\n\n"
        f"\\section{{Conclusion and Limitations}}\n"
        f"% Draft in Unit 3.5 with honest scope boundaries and failure modes.\n\n"
        f"\\bibliographystyle{{plain}}\n"
        f"\\bibliography{{references}}\n\n"
        f"\\appendix\n"
        f"\\section{{Proofs}}\n"
        f"% Draft and audit FIRST (Unit 1) before writing main-body theorem statements.\n\n"
        f"\\end{{document}}\n"
    )


def _safe_extract_zip(zip_path: Path, dest_dir: Path) -> list[str]:
    """Safely extract a zip archive into dest_dir while rejecting Zip-Slip paths."""
    extracted: list[str] = []
    dest_resolved = dest_dir.resolve()
    with zipfile.ZipFile(zip_path, "r") as zf:
        members = [m for m in zf.infolist() if not m.filename.startswith("__MACOSX/")]
        # Detect single top-level wrapper folder so files land cleanly inside manuscript/
        top_dirs = {
            Path(m.filename).parts[0]
            for m in members
            if m.filename and not m.is_dir() and len(Path(m.filename).parts) > 1
        }
        has_root_files = any(
            m.filename and not m.is_dir() and len(Path(m.filename).parts) == 1
            for m in members
        )
        strip_prefix = next(iter(top_dirs)) if (len(top_dirs) == 1 and not has_root_files) else None

        for member in members:
            raw_parts = Path(member.filename).parts
            if not raw_parts:
                continue
            if any(p in ("..", "") for p in raw_parts) or Path(member.filename).is_absolute():
                raise ValueError(f"Unsafe path in template archive: {member.filename!r}")
            if strip_prefix and raw_parts[0] == strip_prefix:
                rel_parts = raw_parts[1:]
            else:
                rel_parts = raw_parts
            if not rel_parts:
                continue
            target = (dest_resolved / Path(*rel_parts)).resolve()
            try:
                target.relative_to(dest_resolved)
            except ValueError as exc:
                raise ValueError(f"Path traversal blocked for archive entry: {member.filename!r}") from exc

            if member.is_dir():
                target.mkdir(parents=True, exist_ok=True)
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                with zf.open(member, "r") as src_f, target.open("wb") as dst_f:
                    shutil.copyfileobj(src_f, dst_f)
                extracted.append(target.relative_to(dest_resolved).as_posix())
    return sorted(extracted)


def _scan_manuscript_template(manuscript_dir: Path) -> dict[str, Any]:
    cls_files = sorted(p.relative_to(manuscript_dir).as_posix() for p in manuscript_dir.rglob("*.cls"))
    sty_files = sorted(p.relative_to(manuscript_dir).as_posix() for p in manuscript_dir.rglob("*.sty"))
    bst_files = sorted(p.relative_to(manuscript_dir).as_posix() for p in manuscript_dir.rglob("*.bst"))
    tex_files = sorted(p.relative_to(manuscript_dir).as_posix() for p in manuscript_dir.rglob("*.tex"))

    main_tex: str | None = None
    doc_class: str | None = None
    column_layout = "unknown"

    # Prefer a .tex containing \documentclass (and preferring main.tex if multiple)
    tex_candidates = sorted(
        tex_files,
        key=lambda rel: (0 if Path(rel).name == "main.tex" else 1, len(Path(rel).parts), rel),
    )
    for rel in tex_candidates:
        txt = (manuscript_dir / rel).read_text(encoding="utf-8", errors="ignore")
        m = re.search(r"\\documentclass\s*(?:\[([^\]]*)\])?\s*\{([^}]+)\}", txt)
        if m:
            main_tex = rel
            opts = (m.group(1) or "").lower()
            doc_class = m.group(2).strip()
            if "twocolumn" in opts or "sigconf" in opts or doc_class.lower() in ("ieeetran",):
                column_layout = "two"
            elif "onecolumn" in opts or "acmsmall" in opts:
                column_layout = "single"
            else:
                column_layout = "two" if "twocolumn" in txt.lower() else "single"
            break

    return {
        "main_tex": main_tex,
        "document_class": doc_class,
        "column_layout": column_layout,
        "cls_files": cls_files,
        "sty_files": sty_files,
        "bst_files": bst_files,
        "tex_files": tex_files,
    }


def _update_workspace_template_metadata(ws: Path, manifest: dict[str, Any]) -> None:
    state_path = ws_path(ws, "state")
    if state_path.exists():
        state = load_json(state_path)
        state["template"] = {
            "status": manifest["status"],
            "source_kind": manifest["source_kind"],
            "source": manifest["source"],
            "main_tex": manifest.get("main_tex"),
            "document_class": manifest.get("document_class"),
            "column_layout": manifest.get("column_layout"),
            "manifest_path": "manuscript/template_manifest.json",
        }
        state["updated_at"] = utc_now()
        atomic_write_json(state_path, state)

    if ws_path(ws, "events").exists() or state_path.exists():
        append_event(
            ws,
            "template_configured",
            {
                "status": manifest["status"],
                "source_kind": manifest["source_kind"],
                "source": manifest["source"],
                "main_tex": manifest.get("main_tex"),
                "document_class": manifest.get("document_class"),
            },
        )


def _download_remote_template(url: str, tmp_dir: Path) -> Path:
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme not in ("http", "https"):
        raise ValueError(f"Unsupported template URL scheme: {parsed.scheme!r} (only http/https allowed)")
    filename = Path(parsed.path).name or "template.zip"
    if not Path(filename).suffix:
        filename = f"{filename}.zip"
    dest = tmp_dir / filename
    req = urllib.request.Request(url, headers={"User-Agent": "EasyARIS-TemplateFetcher/0.3"})
    with urllib.request.urlopen(req, timeout=20.0) as resp:
        total = 0
        with dest.open("wb") as out_f:
            while True:
                chunk = resp.read(65536)
                if not chunk:
                    break
                total += len(chunk)
                if total > MAX_DOWNLOAD_BYTES:
                    raise ValueError(f"Remote template exceeds {MAX_DOWNLOAD_BYTES // (1024 * 1024)} MB safety limit")
                out_f.write(chunk)
    return dest


def apply_template(
    workspace: str | Path,
    source: str | None = None,
    venue_id: str | None = None,
    title: str | None = None,
    page_limit: int | None = None,
    column_layout: str | None = None,
    allow_network: bool = False,
    overwrite: bool = False,
) -> dict[str, Any]:
    """Bind a local, remote (consent-gated), or layout-matched fallback LaTeX template into manuscript/."""
    ws = Path(workspace).resolve()
    manuscript_dir = ws / "manuscript"
    manuscript_dir.mkdir(parents=True, exist_ok=True)
    (manuscript_dir / "figures").mkdir(parents=True, exist_ok=True)
    (manuscript_dir / "tables").mkdir(parents=True, exist_ok=True)

    state_p = ws_path(ws, "state")
    state = load_json(state_p) if state_p.exists() else {}
    resolved_venue = venue_id or state.get("venue_id")
    resolved_title = title or state.get("title") or "Untitled Research Manuscript"
    resolved_page_limit = page_limit
    if resolved_page_limit is None:
        cat = load_catalog()
        v_obj = cat["venues"].get(resolved_venue or "")
        resolved_page_limit = (
            int(v_obj["typical_page_limit"])
            if v_obj and v_obj.get("typical_page_limit")
            else 9
        )
    venue_label = resolved_venue or "generic-preprint"

    src_str = (source or "").strip()
    is_url = src_str.startswith(("http://", "https://"))
    local_candidate = Path(src_str).expanduser() if (src_str and not is_url) else None
    looks_like_path = bool(
        src_str
        and not is_url
        and (
            "/" in src_str
            or "\\" in src_str
            or src_str.startswith((".", "~"))
            or src_str.lower().endswith((".zip", ".tex", ".cls", ".sty"))
        )
    )

    # Case 1: Remote URL — strictly requires user confirmation (--allow-network)
    if is_url and not allow_network:
        manifest = {
            "schema_version": "1.0",
            "configured_at": utc_now(),
            "status": "confirmation_required",
            "source_kind": "url",
            "source": src_str,
            "venue_id": resolved_venue,
            "requires_user_confirmation": True,
            "confirmation_prompt": (
                f"Downloading external LaTeX template from {src_str} requires network access. "
                "Ask the user once for approval, then run:\n"
                f"  ar_cli.py template apply --workspace \"{ws}\" --source \"{src_str}\" --allow-network"
            ),
            "main_tex": None,
            "document_class": None,
            "column_layout": column_layout or "unknown",
            "files": [],
        }
        atomic_write_json(manuscript_dir / "template_manifest.json", manifest)
        _update_workspace_template_metadata(ws, manifest)
        return manifest

    if is_url and allow_network:
        try:
            with tempfile.TemporaryDirectory() as td:
                downloaded = _download_remote_template(src_str, Path(td))
                return apply_template(
                    workspace=ws,
                    source=str(downloaded),
                    venue_id=resolved_venue,
                    title=resolved_title,
                    page_limit=resolved_page_limit,
                    column_layout=column_layout,
                    allow_network=False,
                    overwrite=overwrite,
                ) | {"original_url": src_str, "source_kind": "url_downloaded", "source": src_str}
        except (urllib.error.URLError, OSError, ValueError, zipfile.BadZipFile) as exc:
            manifest = {
                "schema_version": "1.0",
                "configured_at": utc_now(),
                "status": "download_failed",
                "source_kind": "url",
                "source": src_str,
                "venue_id": resolved_venue,
                "error": str(exc),
                "main_tex": None,
                "document_class": None,
                "column_layout": column_layout or "unknown",
                "files": [],
            }
            atomic_write_json(manuscript_dir / "template_manifest.json", manifest)
            _update_workspace_template_metadata(ws, manifest)
            return manifest

    # Case 2: Local file / directory / ZIP
    if local_candidate is not None and (local_candidate.exists() or looks_like_path):
        if not local_candidate.exists():
            raise FileNotFoundError(f"Local template source not found: {local_candidate}")

        copied_files: list[str] = []
        source_size_bytes: int | None = None
        if local_candidate.is_file() and local_candidate.suffix.lower() == ".zip":
            source_size_bytes = local_candidate.stat().st_size
            copied_files = _safe_extract_zip(local_candidate, manuscript_dir)
            source_kind = "local_zip"
        elif local_candidate.is_dir():
            for item in sorted(local_candidate.rglob("*")):
                if item.is_dir() or "__MACOSX" in item.parts or ".git" in item.parts:
                    continue
                rel = item.relative_to(local_candidate)
                dst = manuscript_dir / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(item, dst)
                copied_files.append(rel.as_posix())
            source_kind = "local_dir"
        elif local_candidate.is_file():
            source_size_bytes = local_candidate.stat().st_size
            dst = manuscript_dir / local_candidate.name
            shutil.copy2(local_candidate, dst)
            copied_files.append(local_candidate.name)
            source_kind = f"local_{local_candidate.suffix.lstrip('.').lower() or 'file'}"
        else:
            raise ValueError(f"Unsupported local template source: {local_candidate}")

        # Ensure macros.tex and references.bib exist for modular writing
        if not (manuscript_dir / "macros.tex").exists():
            atomic_write_text(manuscript_dir / "macros.tex", MACROS_STARTER)
        if not (manuscript_dir / "references.bib").exists():
            atomic_write_text(manuscript_dir / "references.bib", BIB_STARTER)

        scan = _scan_manuscript_template(manuscript_dir)
        # If the user supplied only .cls / .sty without a main .tex, scaffold a matching main.tex
        if scan["main_tex"] is None:
            cls_name = Path(scan["cls_files"][0]).stem if scan["cls_files"] else "article"
            sty_names = [Path(s).stem for s in scan["sty_files"]]
            col = column_layout if column_layout in ("single", "two") else (
                "two" if cls_name.lower() in ("ieeetran",) else "single"
            )
            tex_body = _build_starter_main_tex(
                title=resolved_title,
                venue_label=venue_label,
                page_limit=resolved_page_limit,
                doc_class=cls_name,
                class_options="",
                column_layout=col,
                style_packages=sty_names,
                note=f"Auto-wired to supplied local template ({local_candidate.name})",
            )
            atomic_write_text(manuscript_dir / "main.tex", tex_body)
            copied_files = sorted(set(copied_files + ["main.tex"]))
            scan = _scan_manuscript_template(manuscript_dir)

        manifest = {
            "schema_version": "1.0",
            "configured_at": utc_now(),
            "status": "applied",
            "source_kind": source_kind,
            "source": str(local_candidate.resolve()),
            "source_size_bytes": source_size_bytes,
            "venue_id": resolved_venue,
            "page_limit": resolved_page_limit,
            "requires_user_confirmation": False,
            "files": copied_files,
            **scan,
        }
        atomic_write_json(manuscript_dir / "template_manifest.json", manifest)
        _update_workspace_template_metadata(ws, manifest)
        return manifest

    # Case 3: Named venue/class or default venue layout-matched starter
    req_class, class_opts, inferred_col, note = _infer_layout_profile(
        template_name=src_str or None,
        venue_id=resolved_venue,
        column_layout=column_layout,
    )
    local_cls_path = _kpsewhich(f"{req_class}.cls") if req_class != "article" else _kpsewhich("article.cls")
    if req_class != "article" and local_cls_path:
        active_class = req_class
        active_opts = class_opts
        status = "applied_local_tex_class"
        source_kind = "system_tex_class"
        network_suggestion = None
    else:
        active_class = "article"
        active_opts = "10pt,twocolumn" if inferred_col == "two" else "11pt"
        status = "fallback_starter_scaffolded"
        source_kind = "layout_matched_fallback"
        target_label = src_str or venue_label
        network_suggestion = {
            "requires_user_confirmation": True,
            "message": (
                f"Official LaTeX style files for '{target_label}' were not found locally. "
                "A clean, compilable layout-matched fallback has been scaffolded in manuscript/main.tex. "
                "Ask the user once if they want to provide a local .zip template or approve downloading the official template URL."
            ),
        }

    main_tex_path = manuscript_dir / "main.tex"
    created_files: list[str] = []
    if not main_tex_path.exists() or overwrite:
        atomic_write_text(
            main_tex_path,
            _build_starter_main_tex(
                title=resolved_title,
                venue_label=src_str or venue_label,
                page_limit=resolved_page_limit,
                doc_class=active_class,
                class_options=active_opts,
                column_layout=inferred_col,
                note=note,
            ),
        )
        created_files.append("main.tex")
    if not (manuscript_dir / "macros.tex").exists() or overwrite:
        atomic_write_text(manuscript_dir / "macros.tex", MACROS_STARTER)
        created_files.append("macros.tex")
    if not (manuscript_dir / "references.bib").exists() or overwrite:
        atomic_write_text(manuscript_dir / "references.bib", BIB_STARTER)
        created_files.append("references.bib")

    scan = _scan_manuscript_template(manuscript_dir)
    manifest = {
        "schema_version": "1.0",
        "configured_at": utc_now(),
        "status": status,
        "source_kind": source_kind,
        "source": src_str or venue_label,
        "requested_class": req_class,
        "local_class_path": local_cls_path,
        "venue_id": resolved_venue,
        "page_limit": resolved_page_limit,
        "requires_user_confirmation": False,
        "network_fetch_suggestion": network_suggestion,
        "note": note,
        "files": created_files,
        **scan,
    }
    atomic_write_json(manuscript_dir / "template_manifest.json", manifest)
    _update_workspace_template_metadata(ws, manifest)
    return manifest


def inspect_template(workspace: str | Path) -> dict[str, Any]:
    ws = Path(workspace).resolve()
    manuscript_dir = ws / "manuscript"
    manifest_path = manuscript_dir / "template_manifest.json"
    if manifest_path.exists():
        data = load_json(manifest_path)
        data["live_scan"] = _scan_manuscript_template(manuscript_dir)
        return data
    return {
        "status": "not_configured",
        "manuscript_dir": str(manuscript_dir),
        "live_scan": _scan_manuscript_template(manuscript_dir) if manuscript_dir.exists() else {},
    }


def main(argv: list[str] | None = None) -> int:
    from _common import resolve_workspace

    parser = argparse.ArgumentParser(
        description="Bind, inspect, or scaffold conference/journal LaTeX templates in a workspace."
    )
    sub = parser.add_subparsers(dest="subcommand", required=True)

    p_apply = sub.add_parser("apply", help="Apply a local ZIP/dir/file, URL (with --allow-network), or named venue template")
    p_apply.add_argument("source_pos", nargs="?", default=None, help="Optional positional template source (.zip/.tex/dir/URL/venue)")
    p_apply.add_argument("-w", "--workspace", default=None, help="Target workspace path (auto-detected if omitted)")
    p_apply.add_argument("--source", dest="source_opt", default=None, help="Local path (.zip/.tex/.cls/dir), URL, or venue/class name")
    p_apply.add_argument("--venue", default=None, help="Optional venue ID override")
    p_apply.add_argument("--title", default=None, help="Optional manuscript title")
    p_apply.add_argument("--page-limit", type=int, default=None)
    p_apply.add_argument("--column-layout", choices=("single", "two"), default=None)
    p_apply.add_argument(
        "--allow-network",
        action="store_true",
        help="Explicit user approval to download a remote http(s) template URL",
    )
    p_apply.add_argument("--overwrite", action="store_true", help="Overwrite existing starter main.tex")

    p_inspect = sub.add_parser("inspect", help="Inspect the active manuscript template manifest and files")
    p_inspect.add_argument("workspace_pos", nargs="?", default=None, help="Optional workspace path (auto-detected if omitted)")
    p_inspect.add_argument("-w", "--workspace", dest="workspace_opt", default=None)

    args = parser.parse_args(argv)
    if args.subcommand == "apply":
        ws = resolve_workspace(args.workspace, require_existing=False)
        res = apply_template(
            workspace=ws,
            source=args.source_opt or args.source_pos,
            venue_id=args.venue,
            title=args.title,
            page_limit=args.page_limit,
            column_layout=args.column_layout,
            allow_network=args.allow_network,
            overwrite=args.overwrite,
        )
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0 if res.get("status") != "download_failed" else 1

    try:
        ws = resolve_workspace(args.workspace_opt or args.workspace_pos, require_existing=True)
    except FileNotFoundError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    res = inspect_template(ws)
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
