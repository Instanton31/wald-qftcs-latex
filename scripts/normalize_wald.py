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


_IDX_BASE_STOP = {
    "\\sum", "\\int", "\\oint", "\\prod", "\\lim", "\\bigcup", "\\bigcap",
    "\\bigoplus", "\\bigotimes", "\\max", "\\min", "\\sup", "\\inf",
    "\\left", "\\right", "\\big", "\\Big", "\\bigg", "\\Bigg",
    "\\underbrace", "\\overbrace", "\\overset", "\\underset",
    "\\sin", "\\cos", "\\tan", "\\cot", "\\sec", "\\csc",
    "\\sinh", "\\cosh", "\\tanh", "\\ln", "\\log", "\\exp", "\\det", "\\tr",
    "\\mathbb", "\\mathscr", "\\mathcal", "\\mathfrak", "\\mathrm", "\\text",
    "\\mid", "\\otimes",
}
_GREEK_IDX_RE = (
    r"(?:alpha|beta|gamma|delta|epsilon|varepsilon|zeta|eta|theta|vartheta|"
    r"iota|kappa|lambda|mu|nu|xi|pi|rho|varrho|sigma|tau|upsilon|phi|varphi|"
    r"chi|psi|omega|Gamma|Delta|Lambda|Sigma|Omega|Theta|Phi|Psi)"
)


def _parse_tex_group(s: str, pos: int) -> Tuple[str | None, int, int]:
    while pos < len(s) and s[pos] == " ":
        pos += 1
    if pos >= len(s):
        return None, pos, pos
    start = pos
    if s[pos] == "{":
        depth = 1
        j = pos + 1
        while j < len(s) and depth > 0:
            if s[j] == "{":
                depth += 1
            elif s[j] == "}":
                depth -= 1
            j += 1
        if depth != 0:
            return None, start, pos
        return s[pos + 1 : j - 1], start, j
    if s[pos] == "\\":
        m = re.match(r"\\[A-Za-z]+", s[pos:])
        if m:
            return m.group(0), start, pos + len(m.group(0))
    return s[pos], start, pos + 1


def _extract_tex_base(s: str, op_pos: int) -> str | None:
    j = op_pos - 1
    while j >= 0 and s[j] == " ":
        j -= 1
    if j < 0:
        return None
    if s[j] in "}])|":
        return None
    m = re.search(r"(\\[A-Za-z]+|[A-Za-z])$", s[: j + 1])
    if not m or m.group(1) in _IDX_BASE_STOP:
        return None
    return m.group(1)


def _is_tensor_index_group(g: str, is_sup: bool) -> bool:
    s = g.strip()
    if not s:
        return False
    if any(b in s for b in (r"\mathrm", r"\text", r"\mathbf", r"\mathbb", r"\dagger", "*", "+", "-", "/", r"\infty", r"\prime")):
        return False
    if re.fullmatch(r"[\d\s,]+", s) or re.fullmatch(r"\([^)]+\)", s):
        return False
    if is_sup and s in {"H", "E", "K", "T", "R", "M", "P", "S", "N", "W", "I", "V", "U", "O", "Q", "Z", "C", "v"}:
        return False
    if s in {"\\alpha", "\\beta"} and is_sup:
        return False
    t = s
    t = re.sub(r"\\(?:c|l)?dots(?![A-Za-z])", " ", t)
    t = re.sub(r"\\(" + _GREEK_IDX_RE + r")(?![A-Za-z])", " G ", t)
    t = re.sub(r"_\s*\{\s*[a-zA-Z0-9']+\s*\}", "", t)
    t = re.sub(r"_\s*[a-zA-Z0-9]", "", t)
    if not re.fullmatch(r"[a-zA-Z()\[\],\s]+", t):
        return False
    return bool(re.search(r"[a-zA-Z]", t))


def _upgrade_index_dots(g: str) -> str:
    return re.sub(r"\\(?:l)?dots(?![A-Za-z])", r"\\cdots", g)


def _stagger_mixed_tensor_indices(expr: str) -> Tuple[str, int]:
    """Insert {} between adjacent ^ and _ on genuine tensor abstract/component indices."""
    out: list[str] = []
    pos = 0
    changed = 0
    n = len(expr)
    while pos < n:
        c1 = expr.find("^", pos)
        c2 = expr.find("_", pos)
        cands = [c for c in (c1, c2) if c != -1]
        if not cands:
            out.append(expr[pos:])
            break
        op_pos = min(cands)
        op1 = expr[op_pos]
        base = _extract_tex_base(expr, op_pos)
        g1, _st1, end1 = _parse_tex_group(expr, op_pos + 1)
        j = end1
        while j < n and expr[j] == " ":
            j += 1
        if base is not None and g1 is not None and j < n and expr[j] in "^_" and expr[j] != op1:
            op2 = expr[j]
            g2, _st2, end2 = _parse_tex_group(expr, j + 1)
            if g2 is not None:
                sup_g = g1 if op1 == "^" else g2
                sub_g = g2 if op1 == "^" else g1
                if _is_tensor_index_group(sup_g, True) and _is_tensor_index_group(sub_g, False):
                    # Skip non-tensor symbols like y_1^\alpha, y_2^\beta, y_1^v, C_0^\infty
                    if not (base == "y" and sub_g.strip() in {"1", "2"}):
                        g1_clean = _upgrade_index_dots(g1.strip())
                        g2_clean = _upgrade_index_dots(g2.strip())
                        out.append(expr[pos:op_pos])
                        out.append(f"{op1}{{{g1_clean}}}{{}}{op2}{{{g2_clean}}}")
                        pos = end2
                        changed += 1
                        continue
        out.append(expr[pos : op_pos + 1])
        pos = op_pos + 1
    return "".join(out), changed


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
    # Lagrangian \mathfrak{L} (MinerU read as \mathfrak{X} in Ch.2-4;
    # EXCEPT in Ch.3 eqs. 3.2.19/20 where it misread \mathscr{H}, and Ch.3.3 two-level states |\mathfrak{x}_0>, |\mathfrak{x}_1>, |\mathfrak{x}>!)
    if filename in {"cha2.tex", "cha4.tex"}:
        sub(r"\\mathfrak\s*\{\s*X\s*\}", r"\\mathfrak{L}", "lagrangian_L")
    elif filename == "cha3.tex":
        sub(r"(\)\s*_\s*\{?\s*)\\mathfrak\s*\{\s*X\s*\}(\s*\}?)", r"\1\\mathscr{H}\2", "script_FH")
        sub(r"(\|\s*)\\mathfrak\s*\{\s*X\s*\}(\s*(?:_\s*\{?\s*[01]\s*\}?)?\s*(?:>|\\rangle|\\right\\rangle))", r"\1\\mathfrak{x}\2", "two_level_x")
        sub(r"\\left\|\s*\\mathfrak\s*\{\s*X\s*\}(\s*(?:_\s*\{?\s*[01]\s*\}?)?\s*\\right\\rangle)", r"\\left|\\mathfrak{x}\1", "two_level_x")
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

    # 9. Chapter-specific scan-verified OCR repairs (1994 printed edition)
    if filename == "appendix.tex":
        sub(r"\\mathrm\{C\}", "C", "rm_var")
        sub(r"A\^\{a_a\}", r"A^{a}{}_{a}", "stagger_special")
        sub(r"a\(\\xi\)", r"a(\\overline{\\xi})", "ocr_conj")
    elif filename == "cha2.tex":
        sub(r"\\sum_\s*\{\s*v\s*=\s*1\s*\}", r"\\sum_{\\nu = 1}", "ocr_nu")
        sub(r"\\Omega\s*\^\s*\{\s*\\mu\s*v\s*\}", r"\\Omega^{\\mu\\nu}", "ocr_nu")
        sub(r"\\partial\s*y\s*\^\s*\{\s*v\s*\}", r"\\partial y^{\\nu}", "ocr_nu")
        sub(r"\\mu\s*,\s*v\b", r"\\mu, \\nu", "ocr_nu")
        sub(r"\\rho\s*,\s*v\b", r"\\rho, \\nu", "ocr_nu")
        sub(r"\\beta\s*,\s*v\b", r"\\beta, \\nu", "ocr_nu")
        sub(r"\\alpha\s*,\s*v\b", r"\\alpha, \\nu", "ocr_nu")
        sub(r"K_\{\s*\\mu\s*v\s*\}", r"K_{\\mu\\nu}", "ocr_nu")
        sub(r"K_\{\s*\\rho\s*v\s*\}", r"K_{\\rho\\nu}", "ocr_nu")
        sub(r"K_\{\s*\\beta\s*v\s*\}", r"K_{\\beta\\nu}", "ocr_nu")
        sub(r"K_\{\s*\\alpha\s*v\s*\}", r"K_{\\alpha\\nu}", "ocr_nu")
        sub(r"y\s*\^\s*\{\s*v\s*\}", r"y^{\\nu}", "ocr_nu")
        sub(r"y_\{1\}\s*\^\s*\{\s*v\s*\}", r"y_{1}^{\\nu}", "ocr_nu")
        sub(r"y_\{2\}\s*\^\s*\{\s*v\s*\}", r"y_{2}^{\\nu}", "ocr_nu")
        sub(r"y_\{([12])\}\s*\{\}\^\{([\\a-z]+)\}", r"y_{\1}^{\2}", "spacing")
        sub(r"\\left\[\s*\\hat\{\\mathbf\{q\}\}_\{\\mu\},\s*\\hat\{\\mathbf\{p\}\}_\{\\nu\}\s*\\right\]\s*=\s*\\mathrm\{i\}\s*\\left\\\{\s*\\mathbf\{q\}_\{\\mu\},\s*\\hat\{\\mathbf\{p\}\}_\{\\nu\}\s*\\right\\\}\s*=\s*\\mathrm\{i\}\s*\\mathscr\{S\}_\s*\{\s*\\mu\s*\\nu\s*\}", r"[\\hat{\\mathbf{q}}_{\\mu}, \\hat{\\mathbf{p}}_{\\nu}] = \\mathrm{i}\\widehat{\\{\\mathbf{q}_{\\mu}, \\mathbf{p}_{\\nu}\\}} = \\mathrm{i}\\delta_{\\mu\\nu}", "ocr_ccr")
        sub(r"\\hat\{\\mathfrak\{f\}\}_\{\\mathrm\{i\}\}", r"\\hat{f}_{i}", "rm_var")
        sub(r"\\mathrm\{q\}_\{\\mathrm\{i\}\}\s*\(\\mathrm\{t\}\)", r"q_{i}(t)", "rm_var")
        sub(r"\\alpha_\s*\{\\mathrm\{i\}\}\s*\\exp\s*\(-\s*\\mathrm\{i\}\s*\\omega_\s*\{\\mathrm\{i\}\}\s*\\mathrm\{t\}\)", r"\\alpha_{i} \\exp(-\\mathrm{i}\\omega_{i} t)", "rm_var")
        sub(r"\\mathrm\{q\}_\{\\mathrm\{iH\}\}\^\{\\prime\}\s*\(t\)\s*=\s*\\xi_\s*\{\\mathrm\{i\}\}\s*\(t\)\s*\\mathrm\{a\}_\{\\mathrm\{i\}\}\s*\+\s*\\bar\s*\{\\xi\}_\{\\mathrm\{i\}\}\s*\(t\)\s*\\mathrm\{a\}_\{\\mathrm\{i\}\}\^\{\\dagger\}", r"q_{iH}'(t) = \\xi_{i}(t) a_{i} + \\bar{\\xi}_{i}(t) a_{i}^{\\dagger}", "rm_var")
        sub(r"\\mathrm\{p\}_\{\\mathrm\{iH\}\}\^\{\\prime\}\s*\(\\mathrm\{t\}\)\s*=\s*\\mathrm\{dq\}_\{\\mathrm\{iH\}\}\^\{\\prime\}\s*/\s*\\mathrm\{dt\}", r"p_{iH}'(t) = \\dd q_{iH}' / \\dd t", "rm_var")
        sub(r"^\$F'\$", r"$\\mathscr{F}'$", "script_FH")
    elif filename == "cha3.tex":
        sub(r"\\mathrm\{A\}\s*\|\s*\\mathfrak\{x\}_\{0\}\s*>\s*=\s*0,\s*\\quad\s*\\mathrm\{A\}\s*\|\s*\\mathfrak\{x\}_\{1\}\s*>\s*=\s*\|\\mathfrak\{x\}_\{0\}\\rangle", r"A |\\mathfrak{x}_{0}\\rangle = 0, \\quad A |\\mathfrak{x}_{1}\\rangle = |\\mathfrak{x}_{0}\\rangle", "ocr_ket")
        sub(r"\\mathrm\{A\}\s*\|\s*\\mathfrak\{x\}_\{0\}\s*\\rangle", r"A |\\mathfrak{x}_{0}\\rangle", "ocr_ket")
        sub(r"\\mathrm\{A\}\s*\|\s*\\mathfrak\{x\}_\{1\}\s*\\rangle", r"A |\\mathfrak{x}_{1}\\rangle", "ocr_ket")
        sub(r"\\mathrm\{In\}_\{\\psi\}\s*>", r"|n_{\\psi}\\rangle", "ocr_ket")
        sub(r"\(0,\.\.,\s*0,\s*\\psi\^\s*\{a_\{1\}\}\s*\\dots\s*\\psi\^\s*\{a_\{n\}\},\s*0,\s*\\dots\)", r"(0, \\ldots, 0, \\psi^{a_{1}} \\cdots \\psi^{a_{n}}, 0, \\ldots)", "spacing")
        sub(r"\|\s*\\Psi_\s*\{i\}\s*>\s*=\s*\|\\mathfrak\{x\}\\rangle\s*\|n_\{\\psi\}\\rangle", r"|\\Psi_{i}\\rangle = |\\mathfrak{x}\\rangle |n_{\\psi}\\rangle", "ocr_ket")
        sub(r"\\left\|\s*\\Psi_\s*\{i\}\s*>\s*=\s*\\left\[\s*I\s*-\s*i\s*\\int_\s*\{-\s*\\infty\}\^\{\\infty\}\s*\\dd\s*t\s*\(H_\{i\s*n\s*t\}\)_\{I\}\s*\\right\]\s*\\right\|\s*\\Psi_\s*\{i\}\\rangle", r"\\left|\\Psi_{f}\\right\\rangle = \\left[I - \\mathrm{i} \\int_{-\\infty}^{\\infty} \\dd t\\,(H_{\\mathrm{int}})_{I}\\right] \\left|\\Psi_{i}\\right\\rangle", "ocr_ket")
        sub(r"\\mathrm\{H\}_\{\\text\{int\}\}\s*=\s*\\varepsilon\s*\(\\mathrm\{t\}\)\s*\\int\s*\\mathrm\{d\}\^\{3\}\s*\\mathrm\{x\}\s*\\hat\{\\phi\}\s*\(\\mathrm\{x\}\)\s*\[\s*\\mathrm\{F\}\s*\(\\mathrm\{x\}\)\s*\\mathrm\{A\}\s*\+\s*\\mathrm\{h\.c\.\}\s*\]", r"H_{\\mathrm{int}} = \\varepsilon(t) \\int \\dd^{3} x\\,\\hat{\\phi}(\\mathbf{x})\\,[F(\\mathbf{x}) A + \\mathrm{h.c.}]", "rm_var")
        sub(r"\|\\mathfrak\{x\}\s*>", r"|\\mathfrak{x}\\rangle", "ocr_ket")
        sub(r"\\left\|\s*x\s*\\right\\rangle", r"\\left|\\mathfrak{x}\\right\\rangle", "two_level_x")
        sub(r"\|x\s*\\rangle", r"|\\mathfrak{x}\\rangle", "two_level_x")
        sub(r"\\left\|\s*\|\s*\\lambda\s*\|\s*\|\s*\(A\s*\|\\mathfrak\{x\}\\rangle\)\s*\\right\|", r"\\|\\lambda\\|\\,(A|\\mathfrak{x}\\rangle)\\,|", "spacing")
        sub(r"(?<!\|)(?<!\\left\|)\(n\s*-\s*1\)_\{\\psi\}\\rangle", r"|(n - 1)_{\\psi}\\rangle", "ocr_ket")
        sub(r"\|\s*\|\s*\\lambda\s*\|\s*\|", r"\\|\\lambda\\|", "spacing")
        expr = expr.replace(r"\left\|\lambda\| (A | x \rangle) \right|", r"\|\lambda\|\,(A|\mathfrak{x}\rangle)\,|")
        sub(r"I\(n\s*-\s*1\)_\{\\psi\}\s*>", r"|(n - 1)_{\\psi}\\rangle", "ocr_ket")
        sub(r"\\left\|\(n\s*\+\s*1\)\\right\\rangle", r"|(n + 1)'\\rangle", "ocr_ket")
    elif filename == "cha4.tex":
        sub(r"\\mathscr\{S\}_\{\\mu\}\^\{\\mathcal\{C\}\}", r"\\mathscr{S}_{\\mu}^{\\mathbb{C}}", "complex_C")
        sub(r"\\mathfrak\{S\}(?=\s*\$)", r"\\mathscr{L}", "lie_L")
        sub(r"\\mathfrak\{S\}_\{\\mathscr\{O\}\}\s*\\neq\s*\\mathscr\{A\}", r"\\mathscr{S}_{\\mathscr{O}} \\neq \\mathscr{S}", "script_S")
        sub(r"\\mathscr\{O\}\(\\mathscr\{O\}\)", r"\\mathscr{D}(\\mathscr{O})", "script_D")
        sub(r"\\psi\s*\\in\s*\\mathscr\{A\}\s*\\text\{such that\}", r"\\psi \\in \\mathscr{S} \\text{ such that }", "script_S")
        sub(r"\\text\{for all\}", r"\\text{ for all }", "spacing")
        sub(r"\\text\{in\}(?=\s*\\mathscr\{O\})", r"\\text{ in }", "spacing")
        sub(r"\\mathscr\{A\}_\{\\odot\}", r"\\mathscr{A}_{\\mathscr{O}}", "script_O")
        sub(r"^\$O\s*\\subset\s*M\$$", r"$\\mathscr{O} \\subset M$", "script_O")
        sub(r"^\$T_\{O\}\$$", r"$\\mathscr{T}_{\\mathscr{O}}$", "script_T")
        sub(r"^\$S_\{O\}\$$", r"$\\mathscr{S}_{\\mathscr{O}}$", "script_S")
        sub(r"^\$A_\{O\}\s*\\subset\s*A\$$", r"$\\mathscr{A}_{\\mathscr{O}} \\subset \\mathscr{A}$", "script_A")
        sub(r"^\$A_\{O\}\$$", r"$\\mathscr{A}_{\\mathscr{O}}$", "script_A")
        sub(r"^\$A_\{0\}\s*\\neq\s*A\$$", r"$\\mathscr{A}_{\\mathscr{O}} \\neq \\mathscr{A}$", "script_A")
        sub(r"^\$\\omega_\{0\}\$$", r"$\\omega_{\\mathscr{O}}$", "script_O")
        sub(r"\\tau_\{t\}:\s*\\mathscr\{A\}\s*\\to\s*\\mathscr\{A\}", r"\\tau_{t}: \\mathscr{S} \\to \\mathscr{S}", "script_S")
        sub(r"\\mathcal\{L\}\(\\mathscr\{F\}\)", r"\\mathfrak{L}(\\mathscr{F})", "frak_L")
        sub(r"\\mathfrak\{B\}\(\\mathscr\{F\}\)", r"\\mathfrak{L}(\\mathscr{F})", "frak_L")
        sub(r"\\mathfrak\{C\}(?=\s*\\overline)", r"\\mathcal{E}", "op_E")
        sub(r"\\mathrm\{U\}\s*\[\s*\\mathrm\{i\}\s*\\mathrm\{a\}_\{1\}\s*\(\\overline\{\{\\mathrm\{K\}\}\}_\{1\}\s*\\psi\)\s*-\s*\\mathrm\{i\}\s*\\mathrm\{a\}_\{1\}\^\{\\dagger\}\s*\(\\mathrm\{K\}_\{1\}\s*\\psi\)\s*\]\s*\\mathrm\{U\}\^\{-\s*1\}\s*=\s*\\mathrm\{i\}\s*\\mathrm\{a\}_\{2\}\s*\(\\overline\{\{\\mathrm\{K\}\}\}_\{2\}\s*\\psi\)\s*-\s*\\mathrm\{i\}\s*\\mathrm\{a\}_\{2\}\^\{\\dagger\}\s*\(\\mathrm\{K\}_\{2\}\s*\\psi\)", r"U [\\mathrm{i} a_{1}(\\overline{K}_{1}\\psi) - \\mathrm{i} a_{1}^{\\dagger}(K_{1}\\psi)] U^{-1} = \\mathrm{i} a_{2}(\\overline{K}_{2}\\psi) - \\mathrm{i} a_{2}^{\\dagger}(K_{2}\\psi)", "rm_var")
        sub(r"\\mathrm\{Ua\}_\{1\}\s*\(\\overline\{\{\\chi\}\}\)\s*\\mathrm\{U\}\^\{-\s*1\}\s*=\s*\\mathrm\{a\}_\{2\}\s*\(\\overline\{\{\\mathrm\{C\}\}\}\s*\\overline\{\{\\chi\}\}\)\s*-\s*\\mathrm\{a\}_\{2\}\^\{\\dagger\}\s*\(\\overline\{\{\\mathrm\{D\}\}\}\s*\\overline\{\{\\chi\}\}\)", r"U a_{1}(\\overline{\\chi}) U^{-1} = a_{2}(\\overline{C}\\overline{\\chi}) - a_{2}^{\\dagger}(\\overline{D}\\overline{\\chi})", "rm_var")
        sub(r"\\mathrm\{C\}\^\{\\dagger\}\s*\\mathrm\{C\}\s*-\s*\\mathrm\{D\}\^\{\\dagger\}\s*\\mathrm\{D\}\s*=\s*\\mathrm\{I\}", r"C^{\\dagger} C - D^{\\dagger} D = I", "rm_var")
        sub(r"\\mathrm\{C\}\s*\\dagger\s*\\overline\{\\mathrm\{D\}\}\s*=\s*\\mathrm\{D\}\s*\\dagger\s*\\overline\{\\mathrm\{C\}\}", r"C^{\\dagger} \\overline{D} = D^{\\dagger} \\overline{C}", "ocr_dagger")
        sub(r"<\s*K\s*\\psi_\s*\{1\},\s*\\tilde\{h\}\^\{\s*-\s*1\s*\}\s*K\s*\\psi_\s*\{2\}\s*>", r"\\langle K\\psi_{1}, \\tilde{h}^{-1} K\\psi_{2} \\rangle", "angle_ip")
        sub(r"<\s*\\hat\{\\Omega\}\s*\(\\psi_\s*\{1\},\s*\\cdot\)\s*\\hat\{\\Omega\}\s*\(\\psi_\s*\{2\},\s*\\cdot\)\s*>_\{?\\omega\}?", r"\\langle \\hat{\\Omega}(\\psi_{1}, \\cdot)\\hat{\\Omega}(\\psi_{2}, \\cdot) \\rangle_{\\omega}", "angle_ip")
        sub(r"F_\{([12])\}\^\{\\mathrm\{ab\}\}", r"F_{\1}^{ab}", "rm_var")
        sub(r"A_\{([12])\s*\\mathrm\{a\}\}", r"A_{\1 a}", "rm_var")
        sub(r"n_\{\\mathrm\{b\}\}", r"n_{b}", "rm_var")
        sub(r"K:\s*\\mathscr\{S\}_\{\\Lambda\}\^\{\\mathbb\{C\}\}\s*\\to\s*\\overline\{\\mathscr\{H\}\}", r"\\overline{K}: \\mathscr{S}_{\\Lambda}^{\\mathbb{C}} \\to \\overline{\\mathscr{H}}", "ocr_conj")
    elif filename == "cha5.tex":
        sub(r"\\mathrm\{b\}\^\{\\mathrm\{a\}\}\s*=\s*\\mathrm\{a\}\s*\[\s*\\mathrm\{X\}\s*\(\\partial\s*/\s*\\partial\s*\\mathrm\{T\}\)\^\{\\mathrm\{a\}\}\s*\+\s*\\mathrm\{T\}\s*\(\\partial\s*/\s*\\partial\s*\\mathrm\{X\}\)\^\{\\mathrm\{a\}\}\s*\]", r"b^{a} = a [X(\\partial/\\partial T)^{a} + T(\\partial/\\partial X)^{a}]", "rm_var")
        sub(r"\\mathrm\{U\}\s*=\s*\\mathrm\{T\}\s*-\s*\\mathrm\{X\},\s*\\mathrm\{V\}\s*=\s*\\mathrm\{T\}\s*\+\s*\\mathrm\{X\}", r"U = T - X, \\quad V = T + X", "rm_var")
        sub(r"\\mathrm\{v\}\s*=\s*\\frac\{1\}\{a\}\s*\\text\{In\}\s*\|\s*\\mathrm\{V\}\s*\|", r"v = \\frac{1}{a} \\ln |V|", "ocr_ln")
        sub(r"\\mathrm\{u\}\s*=\s*-\s*\\frac\{1\}\{\\mathrm\{a\}\}\s*\\ln\s*\|\s*\\mathrm\{U\}\s*\|", r"u = -\\frac{1}{a} \\ln |U|", "rm_var")
        sub(r"\\hat\{\\widetilde\{f\}\}_\{\\Pi\s*\\omega\}", r"\\hat{\\widetilde{f}}_{\\mathrm{II}\\omega}", "ocr_roman")
        sub(r"\\mathbf\{C\}\s*\\Psi_\s*\{\\mathrm\{i\}\}\s*=\s*\\psi_\s*\{\\mathrm\{II\}\},\s*\\mathbf\{C\}\s*\\Psi_\s*\{\\mathrm\{i\}\}\^\{\\prime\}\s*=\s*\\psi_\s*\{\\mathrm\{III\}\}", r"C\\Psi_{i} = \\psi_{i\\mathrm{I}}, \\quad C\\Psi_{i}' = \\psi_{i\\mathrm{II}}", "ocr_roman")
        sub(r"\\mathrm\{D\}\s*\\Psi_\s*\{\\mathrm\{i\}\}\s*=\s*\\exp\s*\(-\s*\\pi\s*\\omega_\s*\{\\mathrm\{i\}\}\s*/\s*a\)\s*\\overline\{\{\\psi\}\}_\{\\mathrm\{III\}\},\s*\\quad\s*\\mathrm\{D\}\s*\\Psi_\s*\{\\mathrm\{i\}\}\^\{\\prime\}\s*=\s*\\exp\s*\(-\s*\\pi\s*\\omega_\s*\{\\mathrm\{i\}\}\s*/\s*a\)\s*\\overline\{\{\\psi\}\}_\{\\mathrm\{II\}\}", r"D\\Psi_{i} = \\exp(-\\pi\\omega_{i}/a)\\overline{\\psi}_{i\\mathrm{II}}, \\quad D\\Psi_{i}' = \\exp(-\\pi\\omega_{i}/a)\\overline{\\psi}_{i\\mathrm{I}}", "ocr_roman")
        sub(r"\\mathrm\{DC\}\^\{-\s*1\}\s*\\psi_\s*\{\\mathrm\{iI\}\}\s*=\s*\\exp\s*\(-\s*\\pi\s*\\omega_\s*\{\\mathrm\{i\}\}\s*/\s*\\mathrm\{a\}\)\s*\\overline\{\{\\psi\}\}_\{\\mathrm\{III\}\}", r"DC^{-1}\\psi_{i\\mathrm{I}} = \\exp(-\\pi\\omega_{i}/a)\\overline{\\psi}_{i\\mathrm{II}}", "ocr_roman")
        sub(r"\\mathrm\{DC\}\^\{-\s*1\}\s*\\psi_\s*\{\\mathrm\{iII\}\}\s*=\s*\\exp\s*\(-\s*\\pi\s*\\omega_\s*\{\\mathrm\{i\}\}\s*/\s*a\)\s*\\overline\{\{\\psi\}\}_\{\\mathrm\{iI\}\}", r"DC^{-1}\\psi_{i\\mathrm{II}} = \\exp(-\\pi\\omega_{i}/a)\\overline{\\psi}_{i\\mathrm{I}}", "ocr_roman")
        sub(r"\\mathrm\{U\}\s*\\mid\s*0\s*>_\{1\}\s*=\s*\\prod_\s*\{\\mathrm\{i\}\}\s*\\left\\\{\\sum_\s*\{\\mathrm\{n\}\s*=\s*0\}\^\{\\infty\}\s*\\exp\s*\(-\s*n\s*\\pi\s*\\omega_\s*\{\\mathrm\{i\}\}\s*/\s*\\mathrm\{a\}\)\s*\\ln_\s*\{\\mathrm\{iI\}\}\s*>\s*\\otimes\s*\\ln_\s*\{\\mathrm\{iII\}\}\s*>\s*\\right\\\}", r"U |0\\rangle_{1} = \\prod_{i}\\left\\{\\sum_{n=0}^{\\infty} \\exp(-n\\pi\\omega_{i}/a)\\,|n_{i\\mathrm{I}}\\rangle \\otimes |n_{i\\mathrm{II}}\\rangle\\right\\}", "ocr_ket")
        sub(r"\\ln_\{ii\}>", r"|n_{i\\mathrm{I}}\\rangle", "ocr_ket")
        sub(r"\\ln_\{iII\}>", r"|n_{i\\mathrm{II}}\\rangle", "ocr_ket")
        sub(r"1\s*0\^\{2\s*1\}\s*c\s*m\s*/\s*s\s*e\s*c\^\{2\}", r"10^{21}\\,\\mathrm{cm}/\\mathrm{sec}^{2}", "units")
        sub(r"0\s*=\s*\\mathscr\{L\}_\{\\chi\}\s*\\mathrm\{g\}_\{\\mathrm\{ab\}\}\s*=\s*2\s*\\nabla_\s*\{\(a\s*\\chi_\s*\{\\mathrm\{b\}\}\)\}", r"0 = \\mathscr{L}_{\\chi} g_{ab} = 2\\nabla_{(a}\\chi_{b)}", "ocr_killing")
        sub(r"\\mathfrak\{B\}(?=\s*\$)", r"\\mathscr{L}", "lie_L")
        sub(r"\\mathscr\{F\}_\{\\chi\}\s*v\^\{a\}\s*=\s*F\^\{a\}\{\}_\{b\}\s*v\^\{b\}", r"\\mathscr{L}_{\\chi} v^{a} = F^{a}{}_{b} v^{b}", "lie_L")
        sub(r"\\mathscr\{F\}_\{\\chi\}\s*v\^\{a\}\s*=\s*F\^\{a\}_\{b\}\s*v\^\{b\}", r"\\mathscr{L}_{\\chi} v^{a} = F^{a}{}_{b} v^{b}", "lie_L")
        sub(r"\\left\(\\nabla\s*a\s*\\chi\s*b\\right\)", r"(\\nabla^{a}\\chi^{b})", "ocr_sup")
        sub(r"\\mathrm\{V\}\s*=\s*\\exp\s*\(\\kappa\s*\\mathrm\{v\}\)", r"V = \\exp(\\kappa v)", "rm_var")
        sub(r"v\s*=\s*\\frac\{1\}\{\\kappa\}\s*\\left\|\s*n\s*\|\s*V\s*\\right\|", r"v = \\frac{1}{\\kappa} \\ln |V|", "ocr_ln")
        sub(r"1\s*0\^\{-\s*8\}", r"10^{-8}", "spacing")
        sub(r"<\s*0\s*\\mid\s*T\s*\[\s*\\hat\{\\phi\}\s*\(\\mathbf\{x\}\)\s*\\hat\{\\phi\}\s*\(\\mathbf\{x\}\^\{\\prime\}\)\s*\]\s*\\mid\s*0\s*>", r"\\langle 0 | T[\\hat{\\phi}(\\mathbf{x})\\hat{\\phi}(\\mathbf{x}')] | 0 \\rangle", "angle_ip")
    elif filename == "cha6.tex":
        sub(r"\\mathscr\{B\}\s*=\s*\\mathrm\{M\}\s*-\s*\\mathrm\{I\}\^\{-\s*\(\\mathscr\{I\}\^\{\+\}\)\}", r"\\mathscr{B} = M - I^{-}(\\mathscr{I}^{+})", "ocr_bh")
        sub(r"\(\\theta\s*V\)\s*\\mid_\s*\{0\}\^\{\\infty\}", r"(\\theta V)\\big|_{0}^{\\infty}", "spacing")
        sub(r"^\$j\^\{\s*([+-])\s*\}(\.?)\$$", r"$\\mathscr{I}^{\1}\2$", "script_I")
        sub(r"^\$1\^\{\s*\+\s*\}\$$", r"$\\mathscr{I}^{+}$", "script_I")
    elif filename == "cha7.tex":
        sub(r"1\s*0\^\{-\s*5\}\s*\\frac\{M\}\{M_\{\\odot\}\}\s*\\sec", r"10^{-5} \\frac{M}{M_{\\odot}}\\,\\mathrm{sec}", "units")
        sub(r"<\s*\\hat\{\\phi\}\s*\(f_\{1\}\)\s*\\dots\s*\\hat\{\\phi\}\s*\(f_\{n\}\)\s*>_\{?\\omega\}?\s*=\s*<\s*\\hat\{\\Omega\}\s*\(\\psi_\s*\{1\},\s*\\cdot\)\s*\\dots\s*\\hat\{\\Omega\}\s*\(\\psi_\s*\{n\},\s*\\cdot\)\s*>_\{?\\omega\}?", r"\\langle \\hat{\\phi}(f_{1}) \\cdots \\hat{\\phi}(f_{n}) \\rangle_{\\omega} = \\langle \\hat{\\Omega}(\\psi_{1}, \\cdot) \\cdots \\hat{\\Omega}(\\psi_{n}, \\cdot) \\rangle_{\\omega}", "angle_ip")
        sub(r"\\int\s*\\mathfrak\{D\}\s*\[\s*\\text\{paths\}\s*\]\s*\\mathrm\{e\}\s*\^\s*-\s*\\mathscr\{S\}_\s*\{E\}", r"\\int \\mathscr{D}[\\text{paths}]\\,\\mathrm{e}^{-\\mathscr{S}_{E}}", "ocr_path_int")
        sub(r"F_\{\\infty\}\s*=\s*E\s*\\frac\{\\dd\s*x\}\{\\dd\s*y\}", r"F_{\\infty} = E \\frac{\\dd \\chi}{\\dd y}", "ocr_chi")
        sub(r"\\frac\{d\s*\(\\chi\s*P\)\}\{\\dd\s*y\}", r"\\frac{\\dd(\\chi P)}{\\dd y}", "upright_d")
        sub(r"\\mathrm\{W\}_\{\\infty\}\s*=\s*\(1\s*-\s*\\chi\)\s*\\mathrm\{E\}\s*-\s*\\chi\s*\\mathrm\{PV\}", r"W_{\\infty} = (1 - \\chi) E - \\chi PV", "rm_var")
        sub(r"0\s*=\s*\\frac\{\\mathrm\{d\}\s*\(\\Delta\s*M\)\}\{\\mathrm\{dy\}\}\s*=\s*-\s*\\frac\{\\mathrm\{dW\}_\{\\infty\}\}\{\\mathrm\{dy\}\}\s*=\s*-\s*F_\{\\infty\}", r"0 = \\frac{\\dd(\\Delta M)}{\\dd y} = -\\frac{\\dd W_{\\infty}}{\\dd y} = -F_{\\infty}", "upright_d")
        sub(r"\\mathrm\{eV\}\s*\+\s*\\mathrm\{PV\}\s*-\s*\\mathrm\{sTV\}\s*=\s*0", r"eV + PV - sTV = 0", "rm_var")
        sub(r"4\s*\\mathrm\{Vs\}", r"4 Vs", "rm_var")
        sub(r"\\mathbf\{e\}\s*=\s*T_\{a\s*b\}\s*\\chi\s*\^\s*\{a\}\s*\\chi\s*\^\s*\{b\}\s*/\s*\\chi\s*\^\s*\{2\}", r"e = T_{ab}\\chi^{a}\\chi^{b}/\\chi^{2}", "rm_var")
        sub(r"s\s*=\s*-\s*S_\{a\}\s*\\chi\s*a\s*/\s*\\chi", r"s = -S_{a}\\chi^{a}/\\chi", "ocr_sup")
        sub(r"F\s*=\s*\\begin\{array\}\{c\}\s*\\alpha\s*\\\\\s*M\^\{2\}\s*\\end\{array\}", r"F = \\frac{\\alpha}{M^{2}}", "ocr_frac")
        sub(r"\\mathfrak\{D\}(?=\s*\\\(int|\\text|\s*\()", r"\\mathscr{D}", "script_D")
        sub(r"M\s*\\tilde\s*\{\s*M\s*\}\s*_\s*\{\s*\\odot\s*\}", r"M \\sim M_{\\odot}", "ocr_sim")

    # 10. Stagger all mixed tensor abstract/component indices (preserving Wald's slot order)
    expr, n_stag = _stagger_mixed_tensor_indices(expr)
    if n_stag:
        counts["stagger_tensor_slots"] = counts.get("stagger_tensor_slots", 0) + n_stag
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
    sub(r"\bSchrodinger\b", 'Schr\\\\"odinger', "spelling")
    if filename == "cha4.tex":
        sub(r"operators A, B, C, D", r"operators $A, B, C, D$", "math_in_prose")
        sub(r"contained in O then", r"contained in $\\mathscr{O}$ then", "script_O")
        sub(r"associate with O a", r"associate with $\\mathscr{O}$ a", "script_O")
        sub(r"associated with O\.", r"associated with $\\mathscr{O}$.", "script_O")
    if filename == "cha5.tex":
        sub(r"Let h be a Killing horizon", r"Let $\\mathfrak{h}$ be a Killing horizon", "frak_h")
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
    result = "".join(out)
    # Cross-span post-fixes (prose + adjacent inline math)
    if filename == "cha4.tex":
        for pat, repl, key in [
            (r"This symplectic map on \$\\mathscr\{A\}\$", r"This symplectic map on $\\mathscr{S}$", "script_S"),
            (r"of the space, \$T\$, of all test functions", r"of the space, $\\mathscr{T}$, of all test functions", "script_T"),
            (r"with \$\\psi\$ in \$S_\{O\}\$", r"with $\\psi$ in $\\mathscr{S}_{\\mathscr{O}}$", "script_S"),
            (r"a subspace, \$S_\{O\}\$, of S\.", r"a subspace, $\\mathscr{S}_{\\mathscr{O}}$, of $\\mathscr{S}$.", "script_S"),
            (r"open region, \$\\mathscr\{O\}' \\subset \\mathscr\{O\}\$", r"open region, $\\mathscr{O}' \\subset M$", "script_O"),
            (r"and \$\\mathscr\{O\}' \\subset \\mathscr\{O\}\$", r"and $\\mathscr{O}' \\subset M$", "script_O"),
            (r"spacetime \$\(\\mathscr\{O\}, g_\{ab\}\)\$", r"spacetime $(\\mathscr{O}, g_{ab})$", "script_O"),
            (r"is just the Weyl algebra of the spacetime \$\(\\mathscr\{O\}, g_\{ab\}\)\$", r"is just the Weyl algebra of the spacetime $(\\mathscr{O}, g_{ab})$", "script_O"),
            (r"the Weyl algebra, \$\\mathscr\{A\}\$, of \(M, g_\$ab\$", r"the Weyl algebra, $\\mathscr{A}$, of $(M, g_{ab})$", "math_in_prose"),
        ]:
            result, n = re.subn(pat, repl, result)
            if n:
                totals[key] = totals.get(key, 0) + n
        # Fix "(M, g$_{ab}$)" OCR glitch in cha4.tex:562
        if "(M, g$_{ab}$)" in result:
            result = result.replace("(M, g$_{ab}$)", "$(M, g_{ab})$")
            totals["math_in_prose"] = totals.get("math_in_prose", 0) + 1
    if filename == "cha7.tex":
        result, n = re.subn(r"\$\\mathfrak\{D\}\$\s*\(int \$D\(\\Sigma_\{2\}\)\$\)", r"$\\mathscr{D}(\\mathrm{int}\\,D(\\Sigma_{2}))$", result)
        if n:
            totals["script_D"] = totals.get("script_D", 0) + n
        result, n = re.subn(r"\$\\mathfrak\{D\}\$", r"$\\mathscr{D}$", result)
        if n:
            totals["script_D"] = totals.get("script_D", 0) + n
        if r"M\~M$_{\odot}$" in result:
            result = result.replace(r"M\~M$_{\odot}$", r"$M \sim M_{\odot}$")
            totals["ocr_sim"] = totals.get("ocr_sim", 0) + 1
        if r"$\sim$10$^{57}$" in result:
            result = result.replace(r"$\sim$10$^{57}$", r"$\sim 10^{57}$")
            totals["math_in_prose"] = totals.get("math_in_prose", 0) + 1
    if filename == "cha6.tex":
        result = result.replace("This black hole, 13, is comprised", r"This black hole, $\mathscr{B}$, is comprised")
        result = result.replace(r"boundary, $I^{-}(\gamma)$, of the chronological past", r"boundary, $\dot{I}^{-}(\gamma)$, of the chronological past")
        result = result.replace("inex-tendible", "inextendible")
        result = result.replace("defini-tion", "definition")
        result = result.replace("`` $j^{+}$.''", r"``$\mathscr{I}^{+}$.''")
        result = result.replace("for `` $\\mathscr{I}^{+}$.''", r"for ``$\mathscr{I}^{+}$.''")
    return result, totals
