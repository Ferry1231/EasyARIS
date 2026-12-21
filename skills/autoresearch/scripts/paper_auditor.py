#!/usr/bin/env python3
"""Static and compiled LaTeX manuscript auditor.

Checks:
1. Raw code identifier leaks (blocklist + snake_case outside \\texttt/commands/appendix mapping)
2. Table \\caption placed strictly ABOVE \\begin{tabular}
3. Undefined citations/references (?? in source or LaTeX .log) and overfull \\hbox > 2 pt
4. Cross-check of every \\cite{...} key against references.bib and literature/ledger.jsonl
5. Compiled PDF page count against research.yaml page_limit (when pdfinfo is installed)
6. Heuristic detection of 1-2 word or split-word dangling tail lines (via pdftotext or text input)
7. Claim ledger alignment (stale claims or unverified theorem promotions)
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from _common import load_yaml_file, read_jsonl  # noqa: E402
from ledger_validator import validate_claims, validate_literature  # noqa: E402

DEFAULT_CODE_LEAK_BLOCKLIST = (
    "cheb_l1_robust",
    "run_001",
    "plot_data",
    "run_manifest",
    "ar_cli",
    "TODO",
    "FIXME",
    "TBD",
)

# Commands whose braced arguments are expected to contain underscores/identifiers
SAFE_ARG_COMMANDS_RE = re.compile(
    r"\\(?:label|ref|eqref|autoref|cref|Cref|pageref|cite[a-zA-Z*]*|texttt|verb|url|href|"
    r"includegraphics|input|include|bibliography|bibliographystyle|lstinline|path|definecolor|"
    r"newcommand|renewcommand|DeclareMathOperator)\s*(?:\[[^\]]*\]\s*)*\{[^}]*\}"
)
INLINE_MATH_RE = re.compile(r"\$(?:\\\$|[^$])*\$")
DISPLAY_MATH_RE = re.compile(r"\\\[.*?\\\]", re.DOTALL)
SNAKE_CASE_RE = re.compile(r"\b[a-z][a-z0-9]*(?:_[a-z0-9]+){1,}\b")
PLACEHOLDER_R0_RE = re.compile(r"(?<![A-Za-z\\])r\s*=\s*0\b")
BIB_ENTRY_RE = re.compile(r"@\w+\s*\{\s*([^,\s]+)\s*,")
CITE_CMD_RE = re.compile(r"\\cite[a-zA-Z*]*\s*(?:\[[^\]]*\]\s*)*\{([^}]+)\}")
TABLE_BLOCK_RE = re.compile(
    r"\\begin\{table\*?\}(.*?)\\end\{table\*?\}", re.DOTALL
)
OVERFULL_HBOX_RE = re.compile(r"Overfull \\hbox \(([0-9.]+)pt too wide\)")


def _strip_comments(tex: str) -> str:
    out_lines: list[str] = []
    for line in tex.splitlines():
        # Strip unescaped % comments
        cleaned = re.split(r"(?<!\\)%", line, maxsplit=1)[0]
        out_lines.append(cleaned)
    return "\n".join(out_lines)


def _strip_appendix_for_code_scan(tex: str) -> str:
    # Allow explicit code-mapping tables inside \appendix sections
    parts = re.split(r"\\appendix\b", tex, maxsplit=1)
    return parts[0]


def check_table_captions(tex: str, filename: str) -> list[dict[str, Any]]:
    """Flag any table environment where \\caption appears after \\end{tabular*}."""
    issues: list[dict[str, Any]] = []
    clean = _strip_comments(tex)
    for idx, match in enumerate(TABLE_BLOCK_RE.finditer(clean), start=1):
        body = match.group(1)
        end_tab = re.search(r"\\end\{tabular[x*y]?\}", body)
        cap = re.search(r"\\caption(?:\[[^\]]*\])?\{", body)
        if not cap:
            issues.append(
                {
                    "type": "table_missing_caption",
                    "severity": "warning",
                    "file": filename,
                    "detail": f"Table #{idx} is missing a \\caption{{...}}",
                }
            )
        elif end_tab and cap.start() > end_tab.start():
            issues.append(
                {
                    "type": "caption_below_table",
                    "severity": "error",
                    "file": filename,
                    "detail": (
                        f"Table #{idx} places \\caption BELOW \\end{{tabular}}; "
                        "place table captions strictly ABOVE tabular environments"
                    ),
                }
            )
    return issues


def check_code_name_leaks(
    tex: str,
    filename: str,
    blocklist: tuple[str, ...] = DEFAULT_CODE_LEAK_BLOCKLIST,
) -> list[dict[str, Any]]:
    """Detect raw code identifiers (snake_case or blocklisted tokens) in main prose/tables."""
    issues: list[dict[str, Any]] = []
    main_only = _strip_appendix_for_code_scan(_strip_comments(tex))
    # Strip math blocks so subscripts like x_{min} are not flagged
    main_no_display = DISPLAY_MATH_RE.sub(" ", main_only)

    for line_no, raw_line in enumerate(main_no_display.splitlines(), start=1):
        # Remove safe commands & inline math
        scrubbed = SAFE_ARG_COMMANDS_RE.sub(" ", raw_line)
        scrubbed = INLINE_MATH_RE.sub(" ", scrubbed)
        # Skip LaTeX preamble control lines
        if scrubbed.strip().startswith(("\\documentclass", "\\usepackage", "\\RequirePackage")):
            continue

        for token in blocklist:
            if token in scrubbed:
                issues.append(
                    {
                        "type": "code_name_leak",
                        "severity": "error",
                        "file": filename,
                        "line": line_no,
                        "token": token,
                        "detail": f"Blocklisted code/placeholder token {token!r} leaked into main text",
                    }
                )

        for m in SNAKE_CASE_RE.finditer(scrubbed):
            tok = m.group(0)
            if tok in blocklist:
                continue  # already reported
            issues.append(
                {
                    "type": "code_name_leak",
                    "severity": "error",
                    "file": filename,
                    "line": line_no,
                    "token": tok,
                    "detail": f"Raw snake_case identifier {tok!r} leaked outside \\texttt/appendix",
                }
            )

        if PLACEHOLDER_R0_RE.search(scrubbed):
            issues.append(
                {
                    "type": "placeholder_token",
                    "severity": "warning",
                    "file": filename,
                    "line": line_no,
                    "token": "r=0",
                    "detail": "Suspicious 'r=0' placeholder found in main prose/table",
                }
            )

    return issues


def check_undefined_and_macros(tex: str, filename: str) -> list[dict[str, Any]]:
    issues: list[dict[str, Any]] = []
    clean = _strip_comments(tex)
    for line_no, line in enumerate(clean.splitlines(), start=1):
        if "??" in line:
            issues.append(
                {
                    "type": "undefined_ref_marker",
                    "severity": "error",
                    "file": filename,
                    "line": line_no,
                    "detail": "Literal '??' undefined reference/citation marker detected",
                }
            )
    # Check micro-typography recommendations (warning only if main document)
    if "\\documentclass" in clean:
        if "microtype" not in clean:
            issues.append(
                {
                    "type": "missing_microtype",
                    "severity": "warning",
                    "file": filename,
                    "detail": "Consider enabling \\usepackage{microtype} for Unit 4 polish",
                }
            )
        if re.search(r"\\vspace\s*\{\s*-[0-9.]+", clean):
            issues.append(
                {
                    "type": "negative_vspace_hack",
                    "severity": "error",
                    "file": filename,
                    "detail": "Negative \\vspace hack detected; tighten prose instead of distorting spacing",
                }
            )
    return issues


def check_latex_log(log_path: Path) -> list[dict[str, Any]]:
    """Inspect a LaTeX .log file for undefined refs/citations and overfull hboxes > 2pt."""
    issues: list[dict[str, Any]] = []
    if not log_path.exists():
        return issues
    text = log_path.read_text(encoding="utf-8", errors="replace")
    for line_no, line in enumerate(text.splitlines(), start=1):
        if "Citation `" in line and "undefined" in line:
            issues.append(
                {
                    "type": "undefined_citation_log",
                    "severity": "error",
                    "file": log_path.name,
                    "line": line_no,
                    "detail": line.strip(),
                }
            )
        elif "Reference `" in line and "undefined" in line:
            issues.append(
                {
                    "type": "undefined_reference_log",
                    "severity": "error",
                    "file": log_path.name,
                    "line": line_no,
                    "detail": line.strip(),
                }
            )
        else:
            m = OVERFULL_HBOX_RE.search(line)
            if m:
                pts = float(m.group(1))
                if pts > 2.0:
                    issues.append(
                        {
                            "type": "overfull_hbox",
                            "severity": "warning",
                            "file": log_path.name,
                            "line": line_no,
                            "overflow_pt": pts,
                            "detail": f"Overfull \\hbox ({pts:.2f}pt > 2.0pt)",
                        }
                    )
    return issues


def check_citations_against_bib(tex: str, bib_path: Path | None, filename: str) -> list[dict[str, Any]]:
    issues: list[dict[str, Any]] = []
    if bib_path is None or not bib_path.exists():
        return issues
    bib_text = bib_path.read_text(encoding="utf-8", errors="replace")
    bib_keys = set(BIB_ENTRY_RE.findall(bib_text))

    clean = _strip_comments(tex)
    for line_no, line in enumerate(clean.splitlines(), start=1):
        for match in CITE_CMD_RE.finditer(line):
            for key in (k.strip() for k in match.group(1).split(",") if k.strip()):
                if key not in bib_keys:
                    issues.append(
                        {
                            "type": "missing_bib_entry",
                            "severity": "error",
                            "file": filename,
                            "line": line_no,
                            "cite_key": key,
                            "detail": f"Citation key {key!r} not found in {bib_path.name}",
                        }
                    )
    return issues


_PAGE_FOOTER_RE = re.compile(
    r"^(?:"
    r"[-–—\[\(]?\s*(?:page|p\.?|pp\.?)?\s*\d{1,4}(?:\s*(?:/|of)\s*\d{1,4})?\s*[-–—\]\)]?"
    r"|[A-Z]-?\d{1,3}"
    r")$",
    re.IGNORECASE,
)
_ROMAN_PAGE_FOOTER_RE = re.compile(
    r"^[-–—\[\(]?\s*(?:m{0,3}(?:cm|cd|d?c{0,3})(?:xc|xl|l?x{0,3})(?:ix|iv|v?i{0,3}))\s*[-–—\]\)]?$",
    re.IGNORECASE,
)
_NON_PROSE_TAIL_RE = re.compile(
    r"^(?:\d+\.|Table|Figure|Theorem|Lemma|Proposition|Corollary|Definition|Remark|Proof\.?|References|\(|\[\d+\]|[□■∎]|Q\.?E\.?D\.?)$",
    re.IGNORECASE,
)


def _is_page_footer_line(line: str, *, allow_roman: bool = False) -> bool:
    s = line.strip()
    if not s:
        return True
    if _PAGE_FOOTER_RE.fullmatch(s):
        return True
    if allow_roman and 1 <= len(s) <= 8 and _ROMAN_PAGE_FOOTER_RE.fullmatch(s):
        return True
    return False


def detect_dangling_tail_lines(page_text: str) -> list[dict[str, Any]]:
    """Heuristic detector for 1-2 word or split-word dangling paragraph tail lines.

    Operates on extracted PDF page text (from pdftotext) or wrapped text paragraphs.
    Standalone page numbers/footers (e.g. '6', '10', '11', '- 11 -', 'Page 11', 'iv')
    are stripped before inspecting paragraph endings so footers are never false-flagged.
    """
    findings: list[dict[str, Any]] = []
    # Split pages on form-feed if present
    pages = page_text.split("\f")
    for page_idx, page in enumerate(pages, start=1):
        paragraphs = [p for p in re.split(r"\n\s*\n", page) if p.strip()]
        for para_idx, para in enumerate(paragraphs):
            raw_lines = [ln.strip() for ln in para.splitlines() if ln.strip()]
            is_last_para_on_page = para_idx == (len(paragraphs) - 1)
            # Strip trailing standalone page footer numbers attached to the end of a page block
            while raw_lines and _is_page_footer_line(raw_lines[-1], allow_roman=is_last_para_on_page):
                raw_lines.pop()
            # Must be a multi-line body paragraph (>= 3 lines with normal preceding line lengths)
            if len(raw_lines) < 3:
                continue
            prev_lengths = [len(ln) for ln in raw_lines[:-1]]
            avg_prev = sum(prev_lengths) / len(prev_lengths)
            if avg_prev < 42:
                continue  # skip narrow table/equation/heading blocks
            last_line = raw_lines[-1]
            # Ignore headings, numbered items, equation tags, QED marks, or bare numbers/symbols
            if (
                re.match(r"^(\d+\.|Table|Figure|Theorem|Lemma|Proposition|References|\()", last_line)
                or _NON_PROSE_TAIL_RE.fullmatch(last_line)
                or re.fullmatch(r"[\d.,%+\-–—()\[\]\s]+", last_line)
            ):
                continue
            words = last_line.split()
            if 1 <= len(words) <= 2 and len(last_line) <= 22:
                findings.append(
                    {
                        "type": "dangling_tail_line",
                        "severity": "warning",
                        "page": page_idx,
                        "tail_line": last_line,
                        "word_count": len(words),
                        "detail": (
                            f"Page {page_idx}: likely {len(words)}-word dangling tail line "
                            f"{last_line!r}; tighten paragraph by 1-3 words or apply local \\looseness=-1"
                        ),
                    }
                )
    return findings


def _inspect_compiled_pdf(pdf_path: Path, page_limit: int | None) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    meta: dict[str, Any] = {"pdf_path": str(pdf_path), "pages": None, "page_limit": page_limit}
    issues: list[dict[str, Any]] = []

    pdfinfo = shutil.which("pdfinfo")
    if pdfinfo:
        proc = subprocess.run([pdfinfo, str(pdf_path)], capture_output=True, text=True, check=False)
        if proc.returncode == 0:
            for line in proc.stdout.splitlines():
                if line.startswith("Pages:"):
                    try:
                        meta["pages"] = int(line.split(":", 1)[1].strip())
                    except ValueError:
                        pass

    pdftotext = shutil.which("pdftotext")
    if pdftotext:
        proc = subprocess.run(
            [pdftotext, str(pdf_path), "-"],
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode == 0:
            extracted = proc.stdout
            issues.extend(detect_dangling_tail_lines(extracted))
            # Estimate main-body end page (before References / Impact Statement / Appendix)
            pages = extracted.split("\f")
            main_end_page = len(pages)
            for idx, pg in enumerate(pages, start=1):
                if re.search(r"(?m)^\s*(References|Bibliography)\s*$", pg):
                    main_end_page = idx
                    break
            meta["estimated_references_start_page"] = main_end_page
            if page_limit is not None and meta["pages"] is not None:
                if main_end_page > page_limit + 1:
                    issues.append(
                        {
                            "type": "page_limit_exceeded",
                            "severity": "error",
                            "detail": (
                                f"References start on page {main_end_page}, exceeding "
                                f"main-body page_limit={page_limit}"
                            ),
                        }
                    )
    return meta, issues


def audit_paper(
    workspace: str | Path | None = None,
    tex_path: str | Path | None = None,
    bib_path: str | Path | None = None,
    log_path: str | Path | None = None,
    pdf_path: str | Path | None = None,
    extracted_text_path: str | Path | None = None,
    page_limit: int | None = None,
) -> dict[str, Any]:
    """Run all static, bibliography, ledger, log, and PDF checks on a manuscript."""
    ws = Path(workspace).resolve() if workspace else None
    issues: list[dict[str, Any]] = []
    pdf_meta: dict[str, Any] | None = None

    if ws and page_limit is None and (ws / "research.yaml").exists():
        cfg = load_yaml_file(ws / "research.yaml")
        if isinstance(cfg.get("page_limit"), int):
            page_limit = cfg["page_limit"]

    # Resolve tex files
    tex_files: list[Path] = []
    if tex_path:
        tex_files.append(Path(tex_path).resolve())
    elif ws and (ws / "manuscript").exists():
        for tf in sorted((ws / "manuscript").rglob("*.tex")):
            # Exclude standalone figure TikZ files from main prose checks
            if "figures" in tf.relative_to(ws / "manuscript").parts:
                continue
            tex_files.append(tf)

    resolved_bib = Path(bib_path).resolve() if bib_path else (
        (ws / "manuscript" / "references.bib") if ws and (ws / "manuscript" / "references.bib").exists() else None
    )

    for tf in tex_files:
        content = tf.read_text(encoding="utf-8", errors="replace")
        rel_name = tf.relative_to(ws).as_posix() if ws and tf.is_relative_to(ws) else tf.name
        issues.extend(check_table_captions(content, rel_name))
        issues.extend(check_code_name_leaks(content, rel_name))
        issues.extend(check_undefined_and_macros(content, rel_name))
        issues.extend(check_citations_against_bib(content, resolved_bib, rel_name))

    resolved_log = Path(log_path).resolve() if log_path else (
        (ws / "manuscript" / "main.log") if ws and (ws / "manuscript" / "main.log").exists() else None
    )
    if resolved_log:
        issues.extend(check_latex_log(resolved_log))

    resolved_pdf = Path(pdf_path).resolve() if pdf_path else (
        (ws / "manuscript" / "main.pdf") if ws and (ws / "manuscript" / "main.pdf").exists() else None
    )
    if resolved_pdf and resolved_pdf.exists():
        pdf_meta, pdf_issues = _inspect_compiled_pdf(resolved_pdf, page_limit)
        issues.extend(pdf_issues)

    if extracted_text_path:
        ext_text = Path(extracted_text_path).read_text(encoding="utf-8", errors="replace")
        issues.extend(detect_dangling_tail_lines(ext_text))

    # Cross-check workspace literature and claim ledgers if workspace provided
    if ws:
        lit_audit = validate_literature(ws)
        for err in lit_audit["errors"]:
            issues.append({"type": "literature_ledger_error", "severity": "error", "detail": err})
        for warn in lit_audit["warnings"]:
            issues.append({"type": "literature_ledger_warning", "severity": "warning", "detail": warn})

        claims_audit = validate_claims(ws, propagate_stale=False)
        for stale_cid in claims_audit["stale_claims"]:
            issues.append(
                {
                    "type": "stale_claim",
                    "severity": "error",
                    "detail": f"Stale claim {stale_cid} unresolved before manuscript release",
                }
            )
        for promo in claims_audit["unverified_theorem_promotions"]:
            issues.append(
                {
                    "type": "unverified_theorem",
                    "severity": "error",
                    "detail": promo["reason"],
                }
            )

    errors = [i for i in issues if i.get("severity") == "error"]
    warnings = [i for i in issues if i.get("severity") != "error"]

    return {
        "ok": len(errors) == 0,
        "files_audited": [str(f) for f in tex_files],
        "pdf_meta": pdf_meta,
        "error_count": len(errors),
        "warning_count": len(warnings),
        "errors": errors,
        "warnings": warnings,
    }


def main(argv: list[str] | None = None) -> int:
    from _common import resolve_workspace

    parser = argparse.ArgumentParser(description="Audit LaTeX manuscript sources, logs, citations, and PDF.")
    parser.add_argument("workspace_pos", nargs="?", default=None, help="Optional workspace path (auto-detected if omitted)")
    parser.add_argument("-w", "--workspace", dest="workspace_opt", type=Path, default=None)
    parser.add_argument("--tex", type=Path, default=None)
    parser.add_argument("--bib", type=Path, default=None)
    parser.add_argument("--log", type=Path, default=None)
    parser.add_argument("--pdf", type=Path, default=None)
    parser.add_argument("--extracted-text", type=Path, default=None)
    parser.add_argument("--page-limit", type=int, default=None)
    args = parser.parse_args(argv)

    ws_arg = args.workspace_opt or args.workspace_pos
    resolved_ws = None
    if ws_arg is not None:
        resolved_ws = Path(ws_arg).expanduser().resolve()
    elif args.tex is None:
        try:
            resolved_ws = resolve_workspace(None, require_existing=True)
        except FileNotFoundError:
            resolved_ws = None

    report = audit_paper(
        workspace=resolved_ws,
        tex_path=args.tex,
        bib_path=args.bib,
        log_path=args.log,
        pdf_path=args.pdf,
        extracted_text_path=args.extracted_text,
        page_limit=args.page_limit,
    )
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
