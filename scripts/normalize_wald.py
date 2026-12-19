#!/usr/bin/env python3
"""Publication-grade mathematical symbol and typography normalizer for Wald QFTCS.

Called automatically by convert_mineru.py so re-running conversion reproduces the
exact standardized LaTeX deterministically. Verified against the 1994 printed scans.
"""

from __future__ import annotations

import re
from typing import Tuple

# Math span splitter covering equation/equation* environments and inline $...$
MATH_ENV_RE = re.compile(
    r"(\\begin\{equation\*?\}.*?\\end\{equation\*?\}|\$[^$\n]+\$)",
    re.DOTALL,
)


def _normalize_math_span(expr: str, filename: str) -> Tuple[str, dict]:
    counts: dict[str, int] = {}

    def sub(pat: str, repl: str, key: str, flags: int = 0) -> None:
        nonlocal expr
        expr, n = re.subn(pat, repl, expr, flags=flags)
        if n:
            counts[key] = counts.get(key, 0) + n

    # 1. Exact OCR defect repairs verified against original scans
    sub(r"\\ln\s*_?\s*\{?\\psi\}?\s*>", r"|n_{\\psi}\\rangle", "ocr_ket")
    sub(r"<\s*0!\s*\\phi\s*\(x\)\s*\\phi\s*\(x\s*\^\s*\{\\prime\}\)\s*\|\s*0\s*>", r"\\langle 0|\\phi(x)\\phi(x')|0\\rangle", "ocr_vev")
    sub(r"<\s*\\overline\{\\psi_1,\s*\\overline\{\\psi_2\}\}\s*>", r"\\langle \\overline{\\psi}_1, \\overline{\\psi}_2 \\rangle", "ocr_conj_ip")
    sub(r"\(3\)\s*R\b", r"{}^{(3)}\\!R", "ricci3")
    sub(r"\\text\s*\{\s*surface terms\s*\}", r"\\text{``surface terms''}", "surface_terms")
    sub(r'"\s*\\text\{``surface terms\'\'\}"', r"\\text{``surface terms''}", "surface_terms")
    sub(r'"\s*\\text\s*\{\s*surface terms\s*\}\s*"', r"\\text{``surface terms''}", "surface_terms")
    sub(r'``\s*\\text\s*\{\s*surface terms\s*\}\s*\'\'', r"\\text{``surface terms''}", "surface_terms")
    sub(r'""\s*\\text', r"\\text", "surface_terms")
    # Clean literal quotes inside eq. (6.2.13) / (6.2.14) if MinerU kept them
    expr = expr.replace('+" \\text {surface terms}"', r"+ \text{``surface terms''}")
    expr = expr.replace('" \\text {surface terms}"', r"\text{``surface terms''}")
    expr = expr.replace('+" \\text{``surface terms\'\'}"', r"+ \text{``surface terms''}")
    sub(r"\\left\|\(n\+1\)\\right'", r"\\left|(n+1)\\right\\rangle", "ocr_ket")
    sub(r"\\right>", r"\\right\\rangle", "dirac_ket")
    sub(r"\\left<", r"\\left\\langle", "dirac_bra")
    sub(r">\s*O\b", "> 0", "ocr_zero")
    sub(r"<\s*O\b", "< 0", "ocr_zero")

    # 2. Modern SI Kelvin (remove legacy degree symbol before K)
    sub(r"\^\s*\{\s*\\circ\s*\}\s*K", r"\\,\\mathrm{K}", "si_kelvin")
    sub(r"\^\\circ\s*K", r"\\,\\mathrm{K}", "si_kelvin")

    # 3. Canonicalize MinerU's erratic \mathfrak / \mathcal / \mathscr letters
    #    matching Wald's Notation Index & verified 1994 printed pages.
    #    (Handles optional spaces like "\mathfrak {F}", "\mathcal {H}".)
    sub(r"\\(?:mathfrak|mathcal)\s*\{\s*F\s*\}", r"\\mathscr{F}", "script_FH")
    sub(r"\\(?:mathfrak|mathcal)\s*\{\s*H\s*\}", r"\\mathscr{H}", "script_FH")
    sub(r"\\(?:mathfrak|mathcal)\s*\{\s*K\s*\}", r"\\mathscr{K}", "script_K")
    sub(r"\\(?:mathfrak|mathcal)\s*\{\s*T\s*\}", r"\\mathscr{T}", "script_T")
    sub(r"\\mathcal\s*\{\s*S\s*\}", r"\\mathscr{S}", "script_S")
    sub(r"\\mathcal\s*\{\s*B\s*\}", r"\\mathscr{S}", "script_S")

    # Weyl algebra A in Ch.4+ vs solution space S in Ch.2-3
    if filename in {"cha2.tex", "cha3.tex"}:
        sub(r"\\mathcal\s*\{\s*A\s*\}", r"\\mathscr{S}", "script_S")
    else:
        sub(r"\\(?:mathfrak|mathcal)\s*\{\s*A\s*\}", r"\\mathscr{A}", "script_A")

    # Open spacetime region O (Ch.4 & Ch.6) vs observables O (Ch.2)
    if filename in {"cha4.tex", "cha6.tex"}:
        sub(r"\\(?:mathfrak|mathcal)\s*\{\s*O\s*\}", r"\\mathscr{O}", "script_O")
        sub(r"(\\mathscr\{O\}(?:\s*\^?\s*\{?\s*\\?prime\}?|')?)\s*n\s*(\\Sigma)", r"\1 \\cap \2", "ocr_cap")
    # Domain of determinacy D(O) / D(int D(...))
    sub(r"\\mathfrak\s*\{\s*D\s*\}(?=\s*\((?:\\mathscr\{O\}|\\text|int|\\mathrm\{int\}))", r"\\mathscr{D}", "script_D")
    # Null infinity I^\pm / J^\pm
    sub(r"\\mathfrak\s*\{\s*[IJ]\s*\}(?=\s*\^\s*\{?\s*[+\-])", r"\\mathscr{I}", "script_I")
    # Lie derivative L_\xi / L_\chi (MinerU OCR'd cursive L as \mathfrak{S} or \mathfrak{B})
    sub(r"\\mathfrak\s*\{\s*S\s*\}(?=\s*_\s*\{?\s*\\(?:xi|chi))", r"\\mathscr{L}", "lie_L")
    sub(r"\\mathfrak\s*\{\s*B\s*\}(?=\s*g_|\s*_\s*\{?\s*\\chi)", r"\\mathscr{L}", "lie_L")
    # Ch.6 black hole region B = M - I^-(J^+)
    if filename == "cha6.tex":
        sub(r"\\mathrm\s*\{\s*H\s*\}\s*=\s*\\int\s*_\s*\{\s*\\Sigma\s*\}\s*\\mathrm\s*\{\s*NaC\s*\}\s*_\s*\{\s*\\mathrm\s*\{\s*a\s*\}\s*\}", r"H = \\int_{\\Sigma} N^a \\mathfrak{C}_a", "adm_PQ")
        sub(r"\\mathrm\s*\{\s*NaC\s*\}\s*_\s*\{\s*\\mathrm\s*\{\s*a\s*\}\s*\}", r"N^a \\mathfrak{C}_a", "adm_PQ")
        sub(r"\bN\s*a\s*C_\{?a\}?", r"N^a \\mathfrak{C}_a", "adm_PQ")
        sub(r"\\mathfrak\s*\{\s*B\s*\}", r"\\mathscr{B}", "bh_B")
        sub(r"\\mathfrak\s*\{\s*G\s*\}(?=\s*_\s*\{?\s*0\s*\}?)", r"\\mathfrak{C}", "constraint_C")
        sub(r"\\wp(?=\s*\^\s*\{?\s*i\s*j)", r"\\mathfrak{P}", "adm_PQ")
        sub(r"\\mathcal\s*\{\s*P\s*\}(?=\s*\^\s*\{?\s*i\s*j)", r"\\mathfrak{P}", "adm_PQ")
        sub(r"\\mathcal\s*\{\s*Q\s*\}(?=\s*_\s*\{?\s*i\s*j)", r"\\mathfrak{Q}", "adm_PQ")
        sub(r"(?<!\\)\bq(?=\s*_\s*\{?\s*i\s*j)", r"\\mathfrak{Q}", "adm_PQ")

    # Complexification superscript ^C (MinerU read ^C as ^{\mathfrak{C}})
    sub(r"\^\s*\{\s*\\mathfrak\s*\{\s*C\s*\}\s*\}", r"^{\\mathbb{C}}", "complex_C")
    # Lagrangian \mathfrak{L} (MinerU read as \mathfrak{X} in Ch.2-4)
    if filename in {"cha2.tex", "cha3.tex", "cha4.tex"}:
        sub(r"\\mathfrak\s*\{\s*X\s*\}", r"\\mathfrak{L}", "lagrangian_L")
    # Ch.2 configuration manifold Q & cotangent bundle T^*(Q), T^*(N)
    if filename == "cha2.tex":
        sub(r"\\mathfrak\s*\{\s*q\s*\}", r"\\mathfrak{Q}", "config_Q")
        sub(r"T\s*_\s*\{\s*\*\s*\}\s*\(", r"T^*(", "cotangent")
        sub(r"T\s*_\s*\*\s*\(", r"T^*(", "cotangent")
    # Ch.3 tensor power n
    if filename == "cha3.tex":
        sub(r"\\mathfrak\s*\{\s*n\s*\}", r"n", "power_n")
    # Ch.5 operator E = \overline{D} C^{-1}
    if filename == "cha5.tex":
        sub(r"\\mathfrak\s*\{\s*E\s*\}", r"\\mathcal{E}", "op_E")
    # Ch.4 \mathcal{O} -> \mathscr{O} (already handled above)
    # Appendix A.2-A.3 tensor product notation verified against pp. 192-193
    if filename == "appendix.tex":
        sub(r"\\mathbb\s*\{\s*H\s*\}\s*\^\s*n", r"\\overset{n}{\\otimes}\\mathscr{H}", "app_tensor")
        sub(r"\\mathbb\s*\{\s*X\s*\}\s*\^\s*\{\s*\\overline\s*\{\s*\\mathscr\s*\{\s*H\s*\}\s*\}\s*\}", r"\\overset{n}{\\otimes}\\overline{\\mathscr{H}}", "app_tensor")
        sub(r"\\otimes\s*\\mathscr\s*\{\s*H\s*\}\s*=\s*\\mathbb\s*\{\s*C\s*\}", r"\\overset{0}{\\otimes}\\mathscr{H} = \\mathbb{C}", "app_tensor")
        sub(r"\\otimes\s*\\mathfrak\s*\{\s*K\s*\}\s*=\s*\\mathbb\s*\{\s*C\s*\}", r"\\overset{0}{\\otimes}\\mathscr{H} = \\mathbb{C}", "app_tensor")
        sub(r"\\otimes\s*_s\s*\\mathscr\s*\{\s*H\s*\}(?=\s+then\s+consists)", r"\\overset{n}{\\otimes}_s\\mathscr{H}", "app_tensor")
        # Fix A.2.7-A.2.9 prose "where we define \otimes \mathcal{K} = C"
        sub(r"\\otimes\s*\\mathscr\s*\{\s*K\s*\}\s*=\s*\\mathbb\s*\{\s*C\s*\}", r"\\overset{0}{\\otimes}\\mathscr{H} = \\mathbb{C}", "app_tensor")
        sub(r"\\otimes\s*\\mathscr\s*\{\s*K\s*\}\s*=\s*C\b", r"\\overset{0}{\\otimes}\\mathscr{H} = \\mathbb{C}", "app_tensor")
        sub(r"\\otimes\s*\\mathscr\s*\{\s*H\s*\}\s*=\s*C\b", r"\\overset{0}{\\otimes}\\mathscr{H} = \\mathbb{C}", "app_tensor")
        sub(r"\\otimes\s*_\s*\{\s*s\s*\}\s*\\mathscr\s*\{\s*H\s*\}(?!\s*\))", r"\\overset{n}{\\otimes}_s\\mathscr{H}", "app_tensor")

    # 4. Fix \delta misread for cursive solution space \mathscr{S}
    #    (strictly guarded so variations \delta h, \delta \pi, \delta H and Kronecker \delta^a_b are untouched)
    sub(r"\\delta(?=\s*\^\s*\{\s*\\mathbb\s*\{\s*C\s*\}\s*\})", r"\\mathscr{S}", "delta_to_S")
    sub(r"\\delta(?=\s*\^\s*\{\s*\\mathfrak\s*\{\s*C\s*\}\s*\})", r"\\mathscr{S}", "delta_to_S")
    sub(r"\\delta(?=\s*_\s*\{?\s*(?:\\mu|\\mathscr\{O\}|L|E)\s*\}?(?![A-Za-z]))", r"\\mathscr{S}", "delta_to_S")
    sub(r"\\delta(?=\s*(?:\\times|\\to)\s*(?:\\delta|\\mathscr\{|\\mathbb\{R\}))", r"\\mathscr{S}", "delta_to_S")
    sub(r"(?<=\\times)\s*\\delta\b", r" \\mathscr{S}", "delta_to_S")
    sub(r"(?<=\\to)\s*\\delta\b", r" \\mathscr{S}", "delta_to_S")
    sub(r"(?<=\\in)\s*\\delta\b(?!\s*_|\s*\^|\s*[a-zA-Z])", r" \\mathscr{S}", "delta_to_S")
    sub(r"(?<=\()\\delta(?=\s*,\s*\\Omega\s*\))", r"\\mathscr{S}", "delta_to_S")
    # Lone $\delta$ when immediately followed by punctuation/end (only in Ch.2-5 & Ch.7 verified patterns)
    if filename in {"cha2.tex", "cha3.tex", "cha4.tex", "cha5.tex", "cha7.tex"}:
        sub(r"^\$\\delta\$$", r"$\\mathscr{S}$", "delta_to_S")

    # 5. Unwrap spurious MinerU \mathsf{...} wrappers (incl. spaced tokens)
    sub(r"\\mathsf\s*\{\s*R\s*e\s*f\s*\}", r"\\mathrm{Re}\\,f", "unwrap_sf")
    sub(r"\\mathsf\s*\{\s*R\s*e\s*\}", r"\\mathrm{Re}", "unwrap_sf")
    sub(r"\\mathsf\s*\{\s*I\s*m\s*\}", r"\\mathrm{Im}", "unwrap_sf")
    sub(r"\\mathsf\s*\{\s*([A-Za-z](?:\s+[A-Za-z])+)\s*\}", lambda m: " " + re.sub(r"\s+", "", m.group(1)), "unwrap_sf")
    sub(r"\\mathsf\s*\{\s*([A-Za-z]{1,2})\s*\}", r" \1", "unwrap_sf")

    # 6. Modern Dirac bra-kets & inner products / expectation values
    #    First fix MinerU's "10 >" / "10>" OCR misread of "|0>" (handles \otimes10> too).
    sub(r"(?<!\d)10\s*>", r"|0\\rangle", "ket_10")
    #    Bras/kets like <0|...|0>
    sub(r"<\s*0\s*\|\s*([^<>$\n]+?)\s*\|\s*0\s*>", r"\\langle 0|\1|0\\rangle", "vev_0")
    #    Matched \left| ... > -> \left| ... \right\rangle and < ... \right| -> \left\langle ... \right|
    sub(r"\\left\|\s*([^|$\n]{1,30}?)\s*>(?!\s*=)", r"\\left|\1\\right\\rangle", "dirac_ket")
    sub(r"<\s*([^<>$\n]{1,30}?)\s*\\right\|", r"\\left\\langle \1\\right|", "dirac_bra")
    #    Stand-alone kets: |0>, |\Psi_i>, |n_\psi>, |n_{iI}>, |\mathfrak{X}>, |(n+1)>
    sub(r"(?<!\\left)\|\s*([^|$\n]{1,30}?)\s*>(?!\s*=)", r"|\1\\rangle", "dirac_ket")
    #    Empty slot inner product <,> / <, >
    sub(r"<\s*,\s*>", r"\\langle \\,,\\, \\rangle", "angle_ip")
    #    Expectation values and inner products <...> (verified 0 inequalities across all 13 files)
    sub(r"<\s*([^<>$\n=]{1,42}?)\s*>", r"\\langle \1\\rangle", "angle_ip")

    # 7. Standardize upright differential \dd in derivatives and volume elements
    sub(r"\\frac\s*\{\s*d\s*([A-Za-z\\][A-Za-z0-9_{}^\\ ]*?)\s*\}\s*\{\s*(?:\\dd|d)\s*([A-Za-z\\][A-Za-z0-9_{}^\\]*)\s*\}", r"\\frac{\\dd \1}{\\dd \2}", "upright_d")
    sub(r"\\frac\s*\{\s*d\s*\}\s*\{\s*(?:\\dd|d)\s*([A-Za-z\\][A-Za-z0-9_{}^\\]*)\s*\}", r"\\frac{\\dd}{\\dd \1}", "upright_d")
    sub(r"(?<![A-Za-z\\])d\s*\^\s*\{\s*([234])\s*\}\s*x\b", r"\\dd^{\1}x", "upright_d")
    sub(r"(?<![A-Za-z\\])d\s*\^\s*([234])\s*x\b", r"\\dd^{\1}x", "upright_d")
    sub(r"(?<![A-Za-z\\])d\s+([txy]|\\lambda|\\sigma|\\omega)\b(?![A-Za-z])", r"\\dd \1", "upright_d")

    # 8. Tidy MinerU cosmetic spaces inside math commands (safe, improves source readability)
    for cmd in ("frac", "sqrt", "hat", "tilde", "widetilde", "widehat", "overline", "underline", "mathrm", "mathbf", "mathcal", "mathfrak", "mathscr", "mathbb", "text", "left", "right"):
        expr = re.sub(rf"\\{cmd}\s+\{{", rf"\\{cmd}{{", expr)
    expr = re.sub(r"\s+_\s*\{", "_{", expr)
    expr = re.sub(r"\s+\^\s*\{", "^{", expr)
    expr = re.sub(r"  +", " ", expr)
    return expr, counts


def _normalize_prose_span(seg: str, filename: str) -> Tuple[str, dict]:
    counts: dict[str, int] = {}

    def sub(pat: str, repl: str, key: str, flags: int = 0) -> None:
        nonlocal seg
        seg, n = re.subn(pat, repl, seg, flags=flags)
        if n:
            counts[key] = counts.get(key, 0) + n

    # OCR typos verified in audit
    sub(r"\bfor\s+for\b", "for", "dup_word")
    sub(r"\bof\s+of\b", "of", "dup_word")
    sub(r"\bthe\s+the\b", "the", "dup_word")
    sub(r"\bnearly\s+-e\s+and\s+-P\b", r"nearly $-e$ and $-P$", "math_in_prose")
    sub(r"\(3\)\s*R\b", r"${}^{(3)}\!R$", "ricci3")
    sub(r"\bC,\s*\$C'\s*>\s*O\$", r"$C, C' > 0$", "ocr_zero")
    sub(r"\bFeynmann\b", "Feynman", "spelling")
    sub(r"\bet al\s*\(", r"et al.\\ (", "etal_punct")
    sub(r"\beq\.\s*\(", r"eq.~(", "xref_tie")
    sub(r"\beqs\.\s*\(", r"eqs.~(", "xref_tie")
    sub(r"\bfig\.\s+(\d)", r"fig.~\1", "xref_tie")
    sub(r"\bFig\.\s+(\d)", r"Fig.~\1", "xref_tie")
    sub(r"\bsection\s+(\d)", r"section~\1", "xref_tie")
    sub(r"\bsections\s+(\d)", r"sections~\1", "xref_tie")
    sub(r"\bchapter\s+(\d)", r"chapter~\1", "xref_tie")
    sub(r"\bchapters\s+(\d)", r"chapters~\1", "xref_tie")
    sub(r"\bAppendix\s+([A-Z])", r"Appendix~\1", "xref_tie")

    # Stray spaces before closing paren / colon outside math
    sub(r"[ \t]+\)", ")", "spacing")
    sub(r"\([ \t]+", "(", "spacing")
    sub(r"(?<!\\)[ \t]+:(?=\s|$)", ":", "spacing")

    # Split verified merged General Index line
    if filename == "general_index.tex":
        sub(
            r"cosmic censorship 135--37 creation operator 194",
            "cosmic censorship 135--37\n\ncreation operator 194",
            "split_index",
        )
    return seg, counts


def standardize_latex(filename: str, tex: str) -> Tuple[str, dict]:
    """Run all publication-grade normalization rules over a generated .tex file."""
    totals: dict[str, int] = {}
    parts = MATH_ENV_RE.split(tex)
    out: list[str] = []
    for part in parts:
        if not part:
            continue
        is_math = (
            (part.startswith(r"\begin{equation") and part.endswith(r"}"))
            or (part.startswith("$") and part.endswith("$") and len(part) >= 2)
        )
        if is_math:
            conv, c = _normalize_math_span(part, filename)
        else:
            conv, c = _normalize_prose_span(part, filename)
        for k, v in c.items():
            totals[k] = totals.get(k, 0) + v
        out.append(conv)
    return "".join(out), totals
