<#
.SYNOPSIS
    Build XeLaTeX documents under src/ into out/.
.EXAMPLE
    .\build.cmd              # build src\qftcs_wald.tex
    .\build.cmd demo         # build src\example_demo.tex
    .\build.cmd -Clean       # remove auxiliary files and rebuild qftcs_wald.tex
#>
[CmdletBinding()]
param(
    [Parameter(Position = 0)][string]$Target = 'qftcs_wald',
    [switch]$Clean
)

$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$srcDir = Join-Path $root 'src'
$outDir = Join-Path $root 'out'
New-Item -ItemType Directory -Force -Path $outDir | Out-Null

$xelatex = 'D:\texlive\2026\bin\windows\xelatex.exe'
if (-not (Test-Path $xelatex)) {
    $cmd = Get-Command xelatex -ErrorAction SilentlyContinue
    if (-not $cmd) { throw 'xelatex not found in D:\texlive\2026\bin\windows\xelatex.exe or PATH.' }
    $xelatex = $cmd.Source
}

switch -Regex ($Target) {
    '^demo$' { $texFile = 'example_demo.tex' }
    default  { $texFile = ($Target -replace '\.tex$', '') + '.tex' }
}

$fullTex = Join-Path $srcDir $texFile
if (-not (Test-Path $fullTex)) { throw "Target not found: $fullTex" }
$base = [System.IO.Path]::GetFileNameWithoutExtension($texFile)

if ($Clean) {
    Get-ChildItem -LiteralPath $outDir -File -Force |
        Where-Object { $_.BaseName -eq $base -and $_.Extension -ne '.pdf' } |
        Remove-Item -Force
}

Write-Host "==> Building src/$texFile -> out/$base.pdf" -ForegroundColor Cyan
Push-Location $srcDir
try {
    foreach ($pass in 1..2) {
        & $xelatex -interaction=nonstopmode -halt-on-error -output-directory "../out" $texFile | Out-Null
        if ($LASTEXITCODE -ne 0) {
            throw "XeLaTeX pass $pass failed. Check out\$base.log"
        }
    }
} finally {
    Pop-Location
}

if ($Clean) {
    Get-ChildItem -LiteralPath $outDir -File -Force |
        Where-Object { $_.BaseName -eq $base -and $_.Extension -ne '.pdf' } |
        Remove-Item -Force
}

$pdf = Join-Path $outDir "$base.pdf"
$mb = '{0:N2}' -f ((Get-Item -LiteralPath $pdf).Length / 1MB)
Write-Host "  OK  out\$base.pdf ($mb MB)" -ForegroundColor Green
