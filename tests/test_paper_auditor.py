"""Tests for LaTeX paper_auditor.py linting rules."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "skills" / "autoresearch" / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from _common import write_jsonl_atomic  # noqa: E402
from init_project import init_workspace  # noqa: E402
from paper_auditor import audit_paper, detect_dangling_tail_lines  # noqa: E402


class TestPaperAuditor(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.ws = Path(self._tmp.name) / "ws"
        init_workspace(
            workspace=self.ws,
            project_id="paper-audit-test",
            title="Paper Audit Test",
            research_request="Test",
            skip_probe=True,
        )

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_detects_caption_below_table_code_leaks_missing_cites_and_log_issues(self) -> None:
        # Write literature ledger with 1 verified, 1 unverified, 1 abstract_only
        write_jsonl_atomic(
            self.ws / "literature" / "ledger.jsonl",
            [
                {
                    "cite_key": "verified2024",
                    "title": "Verified Paper",
                    "authors": ["A. Smith"],
                    "year": 2024,
                    "verification_status": "verified_full_text",
                },
                {
                    "cite_key": "unverified2025",
                    "title": "Unchecked Preprint",
                    "authors": ["B. Doe"],
                    "year": 2025,
                    "verification_status": "unverified",
                },
                {
                    "cite_key": "abs2023",
                    "title": "Abstract Only Paper",
                    "authors": ["C. Roe"],
                    "year": 2023,
                    "verification_status": "abstract_only",
                },
            ],
        )

        bib_path = self.ws / "manuscript" / "references.bib"
        bib_path.write_text(
            "@article{verified2024, title={Verified Paper}, year={2024}}\n"
            "@article{unverified2025, title={Unchecked}, year={2025}}\n"
            "@article{abs2023, title={Abstract Only}, year={2023}}\n",
            encoding="utf-8",
        )

        bad_tex = r"""\documentclass{article}
\usepackage{microtype}
\begin{document}
We evaluate cheb_l1_robust and custom_solver_v2 on the benchmark, matching \cite{verified2024}.
Our theorem improves the bound of \cite{abs2023}, cites \cite{unverified2025}, and references \cite{ghost2026}.
See Section ?? for details and check placeholder r=0.
\vspace{-4pt}
\begin{table}[t]
\centering
\begin{tabular}{lc}
Method & Gap \\
SOS & 0.0 \\
\end{tabular}
\caption{Caption mistakenly placed below tabular.}
\label{tab:bad_caption}
\end{table}
\appendix
In the appendix mapping, internal_script_name maps to Method A.
\end{document}
"""
        tex_path = self.ws / "manuscript" / "main.tex"
        tex_path.write_text(bad_tex, encoding="utf-8")

        log_path = self.ws / "manuscript" / "main.log"
        log_path.write_text(
            "LaTeX Warning: Citation `ghost2026' on page 1 undefined on input line 5.\n"
            "Overfull \\hbox (4.75pt too wide) in paragraph at lines 4--6\n",
            encoding="utf-8",
        )

        report = audit_paper(workspace=self.ws)
        self.assertFalse(report["ok"])

        error_types = {e["type"] for e in report["errors"]}
        self.assertIn("caption_below_table", error_types)
        self.assertIn("code_name_leak", error_types)
        self.assertIn("missing_bib_entry", error_types)
        self.assertIn("undefined_ref_marker", error_types)
        self.assertIn("undefined_citation_log", error_types)
        self.assertIn("negative_vspace_hack", error_types)
        self.assertIn("literature_ledger_error", error_types)

        # Ensure appendix internal_script_name was NOT flagged as a main-text code leak
        leaked_tokens = {e.get("token") for e in report["errors"] if e["type"] == "code_name_leak"}
        self.assertIn("cheb_l1_robust", leaked_tokens)
        self.assertIn("custom_solver_v2", leaked_tokens)
        self.assertNotIn("internal_script_name", leaked_tokens)

        warn_types = {w["type"] for w in report["warnings"]}
        self.assertIn("overfull_hbox", warn_types)
        self.assertIn("placeholder_token", warn_types)

    def test_clean_manuscript_passes_audit(self) -> None:
        write_jsonl_atomic(
            self.ws / "process" / "literature" / "ledger.jsonl",
            [
                {
                    "cite_key": "lorentz1986",
                    "title": "Bernstein Polynomials",
                    "authors": ["G. G. Lorentz"],
                    "year": 1986,
                    "verification_status": "verified_full_text",
                }
            ],
        )
        (self.ws / "manuscript" / "references.bib").write_text(
            "@book{lorentz1986, title={Bernstein Polynomials}, author={Lorentz}, year={1986}}\n",
            encoding="utf-8",
        )
        clean_tex = r"""\documentclass{article}
\usepackage{microtype}
\begin{document}
We analyze exact polynomial certificates following \cite{lorentz1986}, with $x_{\min} = -1$.
Internal helper names are strictly confined to \texttt{exact_certificate_replay}.
\begin{table}[t]
\centering
\caption{Exact rational gaps for $f(x)=x^2$ on $[-1, 1]$.}
\label{tab:clean_results}
\begin{tabular}{lc}
Method & Gap \\
SOS Degree 2 & 0 \\
\end{tabular}
\end{table}
\end{document}
"""
        (self.ws / "manuscript" / "main.tex").write_text(clean_tex, encoding="utf-8")
        report = audit_paper(workspace=self.ws)
        self.assertTrue(report["ok"], f"Unexpected audit errors: {report['errors']}")
        self.assertEqual(report["error_count"], 0)

    def test_detects_dangling_1_or_2_word_tail_lines(self) -> None:
        sample_page = (
            "This paragraph spans multiple full-width lines across the column so that we\n"
            "can verify our heuristic detector accurately identifies an awkward orphan tail\n"
            "word left hanging at the end of an otherwise well-balanced scientific paragraph\n"
            "here.\n"
            "\n"
            "Meanwhile this second paragraph fills every line cleanly from margin to margin\n"
            "with balanced typography across all three lines and avoids leaving short stubs\n"
            "at the very bottom of the paragraph block cleanly and evenly.\n"
        )
        findings = detect_dangling_tail_lines(sample_page)
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["tail_line"], "here.")
        self.assertEqual(findings[0]["word_count"], 1)

    def test_ignores_standalone_pdf_page_footer_numbers_while_catching_real_orphans(self) -> None:
        # Page 1 ends with bare footer '6', Page 2 with '10', Page 3 with '- 11 -', Page 4 with 'Page 11',
        # Page 5 with Roman numeral 'iv', Page 6 with a REAL dangling tail 'here.' right above footer '11'.
        multi_page = (
            "This paragraph fills every line cleanly across the entire page width so that no\n"
            "awkward orphan word exists at the bottom of the paragraph before the footer line\n"
            "appears cleanly at the bottom margin of the compiled manuscript page.\n"
            "6\n"
            "\f"
            "A second full-width body paragraph ends cleanly at the right margin without any\n"
            "short trailing word, yet pdftotext appends the page footer directly beneath the\n"
            "final line of the paragraph block with no intervening blank separator line.\n"
            "10\n"
            "\f"
            "A third body paragraph with balanced line lengths ends evenly right above a\n"
            "decorated page number footer produced by a conference or journal class style\n"
            "sheet without leaving any dangling single-word stub in the body text.\n"
            "- 11 -\n"
            "\f"
            "A fourth body paragraph tests explicit Page N footers and QED symbols placed at\n"
            "the conclusion of a formal proof block spanning multiple full-width lines across\n"
            "the column right before the footer line.\n"
            "Q.E.D.\n"
            "Page 11\n"
            "\f"
            "A fifth body paragraph tests lowercase Roman numeral front-matter page footers\n"
            "appended immediately below the final full-width line of the preface paragraph\n"
            "without triggering a spurious dangling tail warning in the layout audit.\n"
            "iv\n"
            "\f"
            "This final page intentionally contains a genuine one-word dangling paragraph\n"
            "tail sitting directly above a standalone numeric page footer so we confirm the\n"
            "footer is stripped while the real orphan word is still accurately reported\n"
            "here.\n"
            "11\n"
        )
        findings = detect_dangling_tail_lines(multi_page)
        self.assertEqual(len(findings), 1, f"Unexpected findings: {findings}")
        self.assertEqual(findings[0]["page"], 6)
        self.assertEqual(findings[0]["tail_line"], "here.")
        self.assertEqual(findings[0]["word_count"], 1)


if __name__ == "__main__":
    unittest.main()
