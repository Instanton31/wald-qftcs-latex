# wald-qftcs-latex

Local LaTeX typesetting workspace and reusable MinerU-to-LaTeX pipeline styled after [`myhsia/LaTeX-General-Relativity-R.Wald`](https://github.com/myhsia/LaTeX-General-Relativity-R.Wald), adapted for **TeX Live 2026 + XeLaTeX**.

## Directory Layout

```text
wald-qftcs-latex/
├── .gitignore                 # Excludes local book extracts, chapters, PDFs & aux files
├── LICENSE                    # MIT License (scripts, config & TikZ diagrams only)
├── README.md
├── build.cmd / build.ps1      # Two-pass XeLaTeX build wrapper (outputs to out/)
├── config/
│   ├── book.cfg               # Libertinus + newtxmath[libertine] + XeCJK + custom headings
│   └── figures_wald.cfg       # 7 vector TikZ spacetime diagrams (Fig. 5.1-5.3, 7.1-7.4)
├── scripts/
│   ├── convert_mineru.py      # Deterministic MinerU Markdown -> LaTeX converter
│   └── normalize_wald.py      # Symbol/typography normalizer (script/fraktur, bra-kets, \dd, SI K)
├── src/
│   ├── qftcs_wald.tex         # Main book entry file
│   ├── example_demo.tex       # Copyright-free standalone template & TikZ showcase
│   └── cha/                   # [gitignored] Generated chapter .tex files (preface, cha1-7, appendix, refs, indices)
├── mineru_export/             # [gitignored] Local MinerU Markdown, JSON & manifest.json
└── out/                       # [gitignored] Compiled PDF output (qftcs_wald.pdf)
```

## Requirements

- **TeX Live 2026** (or recent distribution) with `xelatex` and packages: `newtxmath`, `fontspec`, `xeCJK`, `physics2`, `fixdif`, `derivative`, `tensor`, `tocloft`, `titlesec`, `fancyhdr`, `multitoc`, `multicol`, `tikz`, `hyperref`
- Fonts: `Libertinus Serif`, `Libertinus Sans`, `FandolSong` (static OTF bundled with TeX Live; avoids `xdvipdfmx` variable-font issues)
- **Python 3.10+** (standard library only, no third-party pip packages required)

## Local Usage

1. **Convert local MinerU Markdown exports into `src/cha/`** (reads `mineru_export/chapters/` by default):
   ```powershell
   python scripts\convert_mineru.py --all
   ```
   Use `--src <path>` and `--out <path>` to point at different directories, or `--chapters 00_frontmatter 01_ch1_intro` for a subset.

2. **Compile the full local PDF** (`out\qftcs_wald.pdf`):
   ```powershell
   .\build.cmd -Clean
   ```

3. **Compile the copyright-free template & TikZ demo** (`out\example_demo.pdf`):
   ```powershell
   .\build.cmd demo -Clean
   ```

## Design Notes & Adaptations

- Visual language adapted from [`myhsia/LaTeX-General-Relativity-R.Wald`](https://github.com/myhsia/LaTeX-General-Relativity-R.Wald) (Libertinus serif/sans pairing, teal/darkgray palette, dotted vertical chapter rule, running headers, two-column TOC).
- Commercial `mtpro2` replaced with open-source `newtxmath[libertine,cmintegrals,bigdelims,vvarbb]`, keeping the `nxlmi` slanted `\partial` glyph and adding `tensor`.
- Cover artwork and all 7 diagrams in `config/figures_wald.cfg` are drawn in pure vector TikZ.
- `scripts/normalize_wald.py` enforces consistent `\mathscr`/`\mathfrak` notation, modern Dirac `\langle\cdot,\cdot\rangle` / `\left|\cdot\right\rangle`, upright differentials `\dd`, SI Kelvin `\,\mathrm{K}`, and non-breaking cross-reference ties.
