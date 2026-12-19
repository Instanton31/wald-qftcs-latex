#!/usr/bin/env python3
"""Deterministically convert local MinerU Markdown chapters into book.cfg LaTeX.

Reads MinerU-exported .md files on disk and writes chapter .tex files into ./cha/
without requiring manual copy-paste or LLM text regeneration.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Tuple

from normalize_wald import standardize_latex

DEFAULT_SRC = Path(__file__).resolve().parent.parent / "mineru_export" / "chapters"
DEFAULT_OUT = Path(__file__).resolve().parent.parent / "src" / "cha"

ALL_SLUGS = [
    "00_frontmatter",
    "01_ch1_intro",
    "02_ch2_qm_prelim",
    "03_ch3_flat_qft",
    "04_ch4_curved_qft",
    "05_ch5_unruh",
    "06_ch6_classical_bh",
    "07_ch7_hawking",
    "08_appendix",
    "09_refs_index",
]

# MinerU frequently reads Wald's ornate script Hilbert/Fock space letters as fraktur.
SCRIPT_NORMALIZATION = {
    r"\mathfrak{F}": r"\mathscr{F}",
    r"\mathfrak{H}": r"\mathscr{H}",
}

# Map MinerU's image filenames to our hand-crafted TikZ figure macros in figures_wald.tex.
FIGURE_MAP = {
    "page_122_image_2.webp": ("5.1", r"\waldfigFiveOne"),
    "page_141_image_2.webp": ("5.2", r"\waldfigFiveTwo"),
    "page_143_image_9.webp": ("5.3", r"\waldfigFiveThree"),
    "page_167_image_6.webp": ("7.1", r"\waldfigSevenOne"),
    "page_193_image_2.webp": ("7.2", r"\waldfigSevenTwo"),
    "page_195_image_2.webp": ("7.3", r"\waldfigSevenThree"),
    "page_196_image_4.webp": ("7.4", r"\waldfigSevenFour"),
}

MATH_SPLIT_RE = re.compile(r"(\$\$.*?\$\$|\$[^$\n]+\$)", re.DOTALL)

# Outside-math Unicode math/symbol characters emitted by MinerU OCR.
UNICODE_MATH_MAP = {
    "\u00d7": r"$\times$",
    "\u2192": r"$\to$",
    "\u2020": r"$^\dagger$",
    "\u25a1": r"$\square$",
    "\u2460": r"\textcircled{1}",
    "\u0394": r"$\Delta$",
    "\u03a3": r"$\Sigma$",
    "\u03a9": r"$\Omega$",
    "\u03b1": r"$\alpha$",
    "\u03b4": r"$\delta$",
    "\u03ba": r"$\kappa$",
    "\u03bc": r"$\mu$",
    "\u03c0": r"$\pi$",
    "\u03c3": r"$\sigma$",
    "\u03c6": r"$\phi$",
    "\u03c9": r"$\omega$",
    "\u2081": r"$_1$",
    "\u2082": r"$_2$",
    "\u2099": r"$_n$",
    "\u2299": r"$\mathscr{O}$",
    "\u2642": r"$\mathscr{S}$",
    "\u02c6": r"\^{}",
}

THM_RE = re.compile(
    r"^(Theorem|Lemma|Proposition|Corollary)\s+(\d+\.\d+\.\d+)\s*(?:\(([^)]+)\))?\s*:\s*(.*)$"
)


def normalize_math(math_expr: str) -> Tuple[str, int]:
    """Normalize known MinerU OCR glyph quirks inside a math span."""
    changes = 0
    for src, dst in SCRIPT_NORMALIZATION.items():
        count = math_expr.count(src)
        if count:
            math_expr = math_expr.replace(src, dst)
            changes += count
    # Also fix rare Unicode chars & MinerU OCR glitches inside math spans
    math_expr = math_expr.replace(r"\delta^{①}", r"\mathscr{S}^{\mathbb{C}}")
    math_expr = math_expr.replace(r"\right'\left>", r"\right\rangle")
    math_expr = math_expr.replace(r"\ln_{\psi}>", r"|n_{\psi}\rangle")
    math_expr = math_expr.replace(
        r"\text {p\in M I every (past and future) inextendible causal curve}",
        r"p \in M \mid \text{every (past and future) inextendible causal curve}",
    )
    math_expr = math_expr.replace(
        r"\text {through p intersects \Sigma}",
        r"\text{through } p \text{ intersects } \Sigma",
    )
    for uni, repl in [
        ("\u2020", r"\dagger "),
        ("\u00d7", r"\times "),
        ("\u2192", r"\to "),
        ("\u2013", "-"),
        ("\u2014", "-"),
    ]:
        if uni in math_expr:
            math_expr = math_expr.replace(uni, repl)
            changes += 1
    return math_expr, changes


def format_display_eq(body: str, totals: dict) -> str:
    """Wrap a display equation keeping Wald's exact equation number via \\tag."""
    body = body.strip()
    body, c = normalize_math(body)
    totals["math_norm"] += c
    totals["display_eq"] += 1

    tag_m = re.search(r"\\tag\s*\{([^}]+)\}", body)
    if tag_m:
        tag_val = tag_m.group(1).strip()
        body_clean = re.sub(r"\\tag\s*\{[^}]+\}", "", body).strip()
        label = re.sub(r"[^A-Za-z0-9.:\-]", "", tag_val)
        return (
            "\\begin{equation}\n"
            f"  {body_clean} \\tag{{{tag_val}}}\\label{{eq:{label}}}\n"
            "\\end{equation}"
        )
    return f"\\begin{{equation*}}\n  {body}\n\\end{{equation*}}"


def convert_prose_segment(seg: str, quote_state: list[bool]) -> Tuple[str, dict]:
    """Convert non-math prose Markdown to clean LaTeX."""
    stats = {
        "escaped_star": 0,
        "quotes": 0,
        "emdash": 0,
        "sig": 0,
        "etal": 0,
        "specials": 0,
        "unicode": 0,
    }

    # Escape unescaped LaTeX specials BEFORE inserting our own $...$ macros
    # (use plain str.replace to avoid re.sub interpreting \t in \textasciicircum!)
    for ch, repl in [
        ("&", r"\&"),
        ("%", r"\%"),
        ("#", r"\#"),
        ("_", r"\_"),
        ("^", r"\textasciicircum{}"),
        ("~", r"\textasciitilde{}"),
    ]:
        # Only escape occurrences not already preceded by a backslash
        new_seg = []
        idx = 0
        while True:
            pos = seg.find(ch, idx)
            if pos == -1:
                new_seg.append(seg[idx:])
                break
            if pos > 0 and seg[pos - 1] == "\\":
                new_seg.append(seg[idx : pos + 1])
            else:
                new_seg.append(seg[idx:pos] + repl)
                stats["specials"] += 1
            idx = pos + 1
        seg = "".join(new_seg)

    # Known MinerU OCR phrase repairs before generic rules
    seg = seg.replace("\u03bc\u2082:\u03b4\u00d7\u03b4\u2192R", r"$\mu_2 : \mathscr{S} \times \mathscr{S} \to \mathbb{R}$")
    seg = re.sub(r"\b(C, C')\s*>\s*O\b", r"$\1 > 0$", seg)
    seg = re.sub(r"(?<=[\s(])\\textasciitilde\{\}(?=\d|M)", r"$\\sim$", seg)
    seg = re.sub(r"(?<=[\s(])\\~(?=\d|M)", r"$\\sim$", seg)

    # Handle Markdown escaped asterisk used in C\*-algebras, \*-algebra, \*-operation
    seg, n = re.subn(r"([A-Za-z])\\\*(-[A-Za-z])", r"$\1^*$\2", seg)
    stats["escaped_star"] += n
    seg, n = re.subn(r"([A-Za-z])\\\*(?=[-\s.,;:)])", r"$\1^*$", seg)
    stats["escaped_star"] += n
    seg, n = re.subn(r"\\\*(?=-[A-Za-z])", r"$^*$", seg)
    stats["escaped_star"] += n
    seg, n = re.subn(r"\\\*", r"$*$", seg)
    stats["escaped_star"] += n

    # Convert Unicode em-dash / en-dash to TeX ligatures
    n = seg.count("\u2014")
    if n:
        seg = seg.replace("\u2014", "---")
        stats["emdash"] += n
    n = seg.count("\u2013")
    if n:
        seg = seg.replace("\u2013", "--")
        stats["emdash"] += n

    # Convert metric signature tokens outside math
    for pat, repl in [
        (r"(?<!\w)-\+\+\+(?!\w)", r"${-}{+}{+}{+}$"),
        (r"(?<!\w)\+---(?!\w)", r"${+}{-}{-}{-}$"),
    ]:
        seg, n = re.subn(pat, repl, seg)
        stats["sig"] += n

    # Clean OCR typo "et al," -> "et al.," and minor spacing before punctuation
    seg, n = re.subn(r"\bet al,\s*(?=\()", "et al., ", seg)
    stats["etal"] += n
    seg = re.sub(r"[ \t]+([.,;:?!])", r"\1", seg)
    seg = re.sub(r"[ \t]{2,}", " ", seg)

    # Convert Markdown **bold** / *italic* (skip already-replaced math stars)
    seg = re.sub(r"\*\*([^\*\n]+)\*\*", r"\\textbf{\1}", seg)
    seg = re.sub(r"(?<!\$)(?<!\*)\*([^\*\$\n]+)\*(?!\*)(?!\$)", r"\\emph{\1}", seg)

    # Map stray Unicode math glyphs outside math spans
    for uni, repl in UNICODE_MATH_MAP.items():
        cnt = seg.count(uni)
        if cnt:
            seg = seg.replace(uni, repl)
            stats["unicode"] += cnt

    # Pair straight double quotes into TeX `` ... ''
    out = []
    for ch in seg:
        if ch == '"':
            if not quote_state[0]:
                out.append("``")
                quote_state[0] = True
            else:
                out.append("''")
                quote_state[0] = False
            stats["quotes"] += 1
        else:
            out.append(ch)
    seg = "".join(out)
    return seg, stats


def convert_inline_and_text(paragraph: str, totals: dict) -> str:
    """Convert a paragraph preserving inline/display math spans intact."""
    p = paragraph.strip()
    # Fix isolated MinerU stray quote directly preceding inline math, e.g. `(Here " $\int...`
    if p.count('"') % 2 == 1:
        p, n = re.subn(r'([(\s])"\s+(?=\$)', r"\1", p, count=1)
        if n:
            totals["stray_quotes_fixed"] = totals.get("stray_quotes_fixed", 0) + n

    parts = MATH_SPLIT_RE.split(p)
    quote_state = [False]
    rendered: list[str] = []

    for part in parts:
        if not part:
            continue
        if part.startswith("$$") and part.endswith("$$") and len(part) >= 4:
            rendered.append(format_display_eq(part[2:-2], totals))
        elif part.startswith("$") and part.endswith("$") and len(part) >= 2:
            body, c = normalize_math(part)
            totals["math_norm"] += c
            totals["inline_math"] += 1
            rendered.append(body)
        else:
            conv, st = convert_prose_segment(part, quote_state)
            for k, v in st.items():
                totals[k] = totals.get(k, 0) + v
            rendered.append(conv)

    if quote_state[0]:
        totals["unbalanced_quotes"] = totals.get("unbalanced_quotes", 0) + 1
    return "".join(rendered)


def convert_frontmatter(src_md: Path, out_dir: Path) -> dict:
    """Split 00_frontmatter.md into preface.tex and notation.tex (skipping raw TOC)."""
    raw_lines = src_md.read_text(encoding="utf-8").splitlines()
    notation_idx = None
    for idx, line in enumerate(raw_lines):
        if re.match(r"^#+\s*Notation,\s*Conventions,\s*and\s*Terminology\s*$", line.strip()):
            notation_idx = idx
            break
    if notation_idx is None:
        raise ValueError("Could not locate Notation heading in 00_frontmatter.md")

    preface_start = None
    for idx in range(notation_idx):
        s = raw_lines[idx].strip()
        if not s or s.startswith("-") or s.startswith("#"):
            continue
        if len(s) > 120 and not re.search(r"\s\d{1,3}$", s):
            preface_start = idx
            break
    if preface_start is None:
        raise ValueError("Could not locate Preface start in 00_frontmatter.md")

    preface_paras = [l.strip() for l in raw_lines[preface_start:notation_idx] if l.strip()]
    notation_paras = [l.strip() for l in raw_lines[notation_idx + 1 :] if l.strip()]

    totals = {"math_norm": 0, "inline_math": 0, "display_eq": 0}
    preface_body = "\n\n".join(convert_inline_and_text(p, totals) for p in preface_paras)
    notation_body = "\n\n".join(convert_inline_and_text(p, totals) for p in notation_paras)

    preface_tex = (
        "% Auto-generated from MinerU 00_frontmatter.md by convert_mineru.py\n"
        "\\chapter*{Preface}\n"
        "\\addcontentsline{toc}{chapter}{Preface}\n"
        "\\markboth{Preface}{Preface}\n\n"
        f"{preface_body}\n"
    )
    notation_tex = (
        "% Auto-generated from MinerU 00_frontmatter.md by convert_mineru.py\n"
        "\\chapter*{Notation, Conventions, and Terminology}\n"
        "\\addcontentsline{toc}{chapter}{Notation, Conventions, and Terminology}\n"
        "\\markboth{Notation}{Notation}\n\n"
        f"{notation_body}\n"
    )

    preface_tex, p_norm = standardize_latex("preface.tex", preface_tex)
    notation_tex, n_norm = standardize_latex("notation.tex", notation_tex)
    (out_dir / "preface.tex").write_text(preface_tex, encoding="utf-8")
    (out_dir / "notation.tex").write_text(notation_tex, encoding="utf-8")
    return {
        "source": src_md.name,
        "outputs": ["cha/preface.tex", "cha/notation.tex"],
        "preface_paragraphs": len(preface_paras),
        "notation_paragraphs": len(notation_paras),
        "stats": totals,
        "normalized": {"preface": p_norm, "notation": n_norm},
    }


def merge_broken_hyphen_paragraphs(lines: list[str]) -> list[str]:
    """Repair rare MinerU blank-line splits inside a hyphenated word (e.g. Ch.3 L75-L77)."""
    out: list[str] = []
    i = 0
    while i < len(lines):
        cur = lines[i]
        if (
            cur.strip().endswith("-")
            and not cur.strip().startswith("#")
            and not cur.strip().startswith("$$")
            and i + 2 < len(lines)
            and not lines[i + 1].strip()
            and lines[i + 2].strip()
            and re.match(r"^[a-z]", lines[i + 2].strip())
        ):
            out.append(cur.rstrip() + lines[i + 2].lstrip())
            i += 3
            continue
        out.append(cur)
        i += 1
    return out


def convert_chapter_md(src_md: Path, out_tex: Path, is_appendix: bool = False) -> dict:
    """Convert a numbered MinerU chapter or appendix Markdown file to LaTeX."""
    raw_lines = merge_broken_hyphen_paragraphs(src_md.read_text(encoding="utf-8").splitlines())
    blocks: list[str] = []
    totals = {"math_norm": 0, "inline_math": 0, "display_eq": 0}
    counts = {"chapters": 0, "sections": 0, "subsections": 0, "theorems": 0, "figures": 0, "paragraphs": 0}

    buf: list[str] = []

    def flush_buf() -> None:
        if not buf:
            return
        para = " ".join(buf)
        buf.clear()
        thm_m = THM_RE.match(para.strip())
        if thm_m:
            kind, num, note, body = thm_m.group(1), thm_m.group(2), thm_m.group(3), thm_m.group(4)
            env = kind.lower()
            lbl_prefix = {"Theorem": "thm", "Lemma": "lem", "Proposition": "prop", "Corollary": "cor"}[kind]
            opt = f"[{convert_inline_and_text(note.strip(), totals)}]" if note else ""
            body_tex = convert_inline_and_text(body.strip(), totals)
            blocks.append(f"\\begin{{{env}}}{opt}\\label{{{lbl_prefix}:{num}}}\n  {body_tex}\n\\end{{{env}}}")
            counts["theorems"] += 1
            return
        blocks.append(convert_inline_and_text(para, totals))
        counts["paragraphs"] += 1

    i = 0
    while i < len(raw_lines):
        s = raw_lines[i].strip()
        if not s:
            flush_buf()
            i += 1
            continue

        # Multi-line display math: standalone "$$" ... "$$"
        if s == "$$":
            flush_buf()
            math_lines = []
            i += 1
            while i < len(raw_lines) and raw_lines[i].strip() != "$$":
                math_lines.append(raw_lines[i].strip())
                i += 1
            blocks.append(format_display_eq(" ".join(math_lines), totals))
            i += 1  # skip closing $$
            continue

        # Single-line display math: "$$ ... $$"
        if s.startswith("$$") and s.endswith("$$") and len(s) >= 4:
            flush_buf()
            blocks.append(format_display_eq(s[2:-2], totals))
            i += 1
            continue

        # Image reference -> inline TikZ figure + following "Figure X.Y. ..." caption
        img_m = re.match(r"^!\[(.*?)\]\((.*?)\)$", s)
        if img_m:
            flush_buf()
            img_name = Path(img_m.group(2)).name
            caption = ""
            # Peek ahead past optional blank line for "Figure X.Y." caption
            j = i + 1
            while j < len(raw_lines) and not raw_lines[j].strip():
                j += 1
            if j < len(raw_lines):
                cap_m = re.match(r"^Figure\s+(\d+\.\d+)\.\s*(.+)$", raw_lines[j].strip())
                if cap_m:
                    caption = convert_inline_and_text(cap_m.group(2).strip(), totals)
                    i = j
            if img_name in FIGURE_MAP:
                fig_num, macro = FIGURE_MAP[img_name]
                blocks.append(
                    "\\begin{figure}[!ht]\n"
                    "  \\centering\n"
                    f"  {macro}\n"
                    f"  \\caption{{{caption}}}\\label{{fig:{fig_num}}}\n"
                    "\\end{figure}"
                )
            else:
                blocks.append(f"% TODO: replace unmapped figure {img_name}: {caption}")
            counts["figures"] += 1
            i += 1
            continue

        # Heading detection (#, ##, ###)
        h_m = re.match(r"^#+\s+(.*)$", s)
        if h_m:
            flush_buf()
            title = h_m.group(1).strip()
            if is_appendix and re.match(r"^Appendix\s*:", title, re.IGNORECASE):
                clean = re.sub(r"^Appendix\s*:\s*", "", title, flags=re.IGNORECASE).strip()
                blocks.append(f"\\appendix\n\\chapter{{{clean}}}\\label{{ch:appendix}}")
                counts["chapters"] += 1
            else:
                sub_m = re.match(r"^([A-Z\d]+\.\d+\.\d+)\s+(.+)$", title)
                sec_m = re.match(r"^([A-Z\d]+\.\d+)\s+(.+)$", title)
                ch_m = re.match(r"^(\d+)\s+(.+)$", title)
                if sub_m:
                    blocks.append(f"\\subsection{{{sub_m.group(2).strip()}}}\\label{{sub:{sub_m.group(1)}}}")
                    counts["subsections"] += 1
                elif sec_m:
                    blocks.append(f"\\section{{{sec_m.group(2).strip()}}}\\label{{sec:{sec_m.group(1)}}}")
                    counts["sections"] += 1
                elif ch_m:
                    blocks.append(f"\\chapter{{{ch_m.group(2).strip()}}}\\label{{ch:{ch_m.group(1)}}}")
                    counts["chapters"] += 1
                else:
                    blocks.append(f"\\section*{{{title}}}")
            i += 1
            continue

        buf.append(s)
        i += 1

    flush_buf()
    header = f"% Auto-generated from MinerU {src_md.name} by convert_mineru.py\n"
    full_tex, norm_stats = standardize_latex(out_tex.name, header + "\n\n".join(blocks) + "\n")
    out_tex.write_text(full_tex, encoding="utf-8")
    return {
        "source": src_md.name,
        "outputs": [f"cha/{out_tex.name}"],
        "counts": counts,
        "stats": totals,
        "normalized": norm_stats,
    }


def clean_notation_symbol(sym: str) -> str:
    """Repair known MinerU OCR symbol glitches in the Notation Index left column."""
    exact_map = {
        r"a, a†": r"$a, a^\dagger$",
        "A": r"$\mathscr{A}$",
        "A⊙": r"$\mathscr{A}_{\mathscr{O}}$",
        "C,D": r"$C, D$",
        "D(⊙)": r"$D(\mathscr{O})$",
        "D(Σ)": r"$D(\Sigma)$",
        "E": r"$E$",
        "Fs(H)": r"$\mathscr{F}_s(\mathscr{H})$",
        "φ": r"$\phi$",
        "ˆf(f)": r"$\hat{\phi}(f)$",
        "gab": r"$g_{ab}$",
        "H": r"$\mathscr{H}$",
        "Hin": r"$\mathscr{H}_{\mathrm{in}}$",
        "Hout": r"$\mathscr{H}_{\mathrm{out}}$",
        "hA, hB": r"$h_A, h_B$",
        "h+": r"$h^+$",
        "j+, j-": r"$\mathscr{I}^+, \mathscr{I}^-$",
        "K": r"$K$",
        "κ": r"$\kappa$",
        "M": r"$M$",
        "μ": r"$\mu$",
        "π": r"$\pi$",
        "δ": r"$\mathscr{S}$",
        "δC": r"$\mathscr{S}^{\mathbb{C}}$",
        "δμ": r"$\mathscr{S}_\mu$",
        "δ⊙": r"$\mathscr{S}_{\mathscr{O}}$",
        "T": r"$\mathscr{T}$",
        "Tab": r"$T_{ab}$",
        "U": r"$U$",
        "v": r"$v$",
        "V": r"$V$",
        "Ω": r"$\Omega$",
    }
    return exact_map.get(sym, sym)


def convert_refs_and_index(src_md: Path, out_dir: Path) -> dict:
    """Split 09_refs_index.md into references.tex, notation_index.tex, and general_index.tex."""
    lines = src_md.read_text(encoding="utf-8").splitlines()

    # Boundaries verified structurally:
    #   L1..L213: References (entries separated by blank lines)
    #   L215..L255: Notation Index (starts with "a, a†", ends before "Italic page numbers")
    #   L256..end: General Index
    not_start = next(i for i, l in enumerate(lines) if l.strip().startswith("a, a\u2020"))
    gen_start = next(i for i, l in enumerate(lines) if l.strip().startswith("Italic page numbers"))

    ref_lines = [l.strip() for l in lines[:not_start] if l.strip()]
    not_lines = [l.strip() for l in lines[not_start:gen_start] if l.strip()]
    gen_lines = [l.strip() for l in lines[gen_start:] if l.strip()]

    totals = {"math_norm": 0, "inline_math": 0, "display_eq": 0}

    # References
    refs_body = "\n\n".join(convert_inline_and_text(l, totals) for l in ref_lines)
    refs_tex = (
        "% Auto-generated from MinerU 09_refs_index.md by convert_mineru.py\n"
        "\\chapter*{References}\n"
        "\\addcontentsline{toc}{chapter}{References}\n"
        "\\markboth{References}{References}\n\n"
        "\\begin{waldrefs}\n"
        f"{refs_body}\n"
        "\\end{waldrefs}\n"
    )

    # Notation Index (join wrapped continuation lines like L250 "angular velocity...")
    merged_not: list[str] = []
    for l in not_lines:
        if l.startswith("angular velocity"):
            if merged_not:
                merged_not[-1] += " " + l
        else:
            merged_not.append(l)

    not_rows = []
    for row in merged_not:
        if row.startswith("$"):
            m = re.match(r"^(\$[^$]+\$)\s+(.*)$", row)
            sym_tex, desc = (m.group(1), m.group(2)) if m else (row, "")
        else:
            parts = row.split(maxsplit=1)
            raw_sym = parts[0]
            desc = parts[1] if len(parts) > 1 else ""
            if raw_sym in {"a,", "hA,", "j+,"} and desc.startswith(("a\u2020", "hB", "j-")):
                nxt = desc.split(maxsplit=1)
                raw_sym = f"{raw_sym} {nxt[0]}"
                desc = nxt[1] if len(nxt) > 1 else ""
            sym_tex = clean_notation_symbol(raw_sym)
            # Disambiguate duplicate keys in Notation Index
            if raw_sym == "M" and "phase space" in desc:
                sym_tex = r"$\mathfrak{M}$"
            elif raw_sym == "H" and "complex conjugate" in desc:
                sym_tex = r"$\overline{\mathscr{H}}$"
        desc = desc.replace("retarted", "retarded")
        desc = desc.replace("\u2642", r"$\mathscr{S}$").replace("\u2299", r"$\mathscr{O}$")
        desc = desc.replace("or \u03b4 ", r"or $\mathscr{S}$ ")
        desc = desc.replace("of A ", r"of $\mathscr{A}$ ")
        desc = desc.replace("to H ", r"to $\mathscr{H}$ ").replace("of H ", r"of $\mathscr{H}$ ")
        desc = desc.replace("on M ", r"on $M$ ").replace("on \u03b4 ", r"on $\mathscr{S}$ ")
        desc_tex = convert_inline_and_text(desc, totals)
        not_rows.append(f"  {sym_tex} & {desc_tex} \\\\")

    not_tex = (
        "% Auto-generated from MinerU 09_refs_index.md by convert_mineru.py\n"
        "\\chapter*{Notation Index}\n"
        "\\addcontentsline{toc}{chapter}{Notation Index}\n"
        "\\markboth{Notation Index}{Notation Index}\n\n"
        "{\\small\\itshape Page numbers in the Notation and General Indices refer to the original 1994 printed edition.}\\par\\medskip\n"
        "{\\small\n"
        "\\begin{tabularx}{\\textwidth}{@{}l X@{}}\n"
        "  \\toprule\n"
        + "\n".join(not_rows)
        + "\n  \\bottomrule\n"
        "\\end{tabularx}\n"
        "}\n"
    )

    # General Index
    gen_intro = convert_inline_and_text(gen_lines[0], totals)
    gen_entries = "\n\n".join(convert_inline_and_text(l, totals) for l in gen_lines[1:])
    gen_tex = (
        "% Auto-generated from MinerU 09_refs_index.md by convert_mineru.py\n"
        "\\chapter*{General Index}\n"
        "\\addcontentsline{toc}{chapter}{General Index}\n"
        "\\markboth{General Index}{General Index}\n\n"
        f"{{\\small\\itshape {gen_intro} Page numbers refer to the original 1994 printed edition.}}\\par\\medskip\n"
        "\\begin{waldindex}\n"
        f"{gen_entries}\n"
        "\\end{waldindex}\n"
    )

    refs_tex, r_norm = standardize_latex("references.tex", refs_tex)
    not_tex, ni_norm = standardize_latex("notation_index.tex", not_tex)
    gen_tex, g_norm = standardize_latex("general_index.tex", gen_tex)
    (out_dir / "references.tex").write_text(refs_tex, encoding="utf-8")
    (out_dir / "notation_index.tex").write_text(not_tex, encoding="utf-8")
    (out_dir / "general_index.tex").write_text(gen_tex, encoding="utf-8")
    return {
        "source": src_md.name,
        "outputs": ["cha/references.tex", "cha/notation_index.tex", "cha/general_index.tex"],
        "references_count": len(ref_lines),
        "notation_rows": len(not_rows),
        "index_entries": len(gen_lines) - 1,
        "stats": totals,
        "normalized": {"refs": r_norm, "notation_index": ni_norm, "general_index": g_norm},
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert MinerU Markdown chapters to LaTeX.")
    parser.add_argument("--src", type=Path, default=DEFAULT_SRC)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--all", action="store_true", help="Convert all chapters 00..09.")
    parser.add_argument("--chapters", nargs="+", default=None, help="Specific MinerU folder slugs.")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    slugs = ALL_SLUGS if args.all or not args.chapters else args.chapters
    report = []
    for slug in slugs:
        md_path = args.src / slug / f"{slug}.md"
        if not md_path.exists():
            raise FileNotFoundError(f"Missing MinerU markdown: {md_path}")
        if slug == "00_frontmatter":
            report.append(convert_frontmatter(md_path, args.out))
        elif slug == "08_appendix":
            report.append(convert_chapter_md(md_path, args.out / "appendix.tex", is_appendix=True))
        elif slug == "09_refs_index":
            report.append(convert_refs_and_index(md_path, args.out))
        else:
            m = re.match(r"^0?(\d+)_", slug)
            out_name = f"cha{m.group(1)}.tex" if m else f"{slug}.tex"
            report.append(convert_chapter_md(md_path, args.out / out_name))

    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
