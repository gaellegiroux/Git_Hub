# Exporte index.html en PDF, via Microsoft Edge en mode headless.
# Le PDF reprend la version portfolio (index.html), sans le pied de page web.
# Usage : powershell -ExecutionPolicy Bypass -File outils/exporter_pdf.ps1

$ErrorActionPreference = "Stop"
$racine = Split-Path -Parent $PSScriptRoot
$html = Join-Path $racine "index.html"
$pdf = Join-Path $racine "Guide_Git_GitHub_Debutant.pdf"
$temporaire = Join-Path $racine "_impression.html"

$edge = "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if (-not (Test-Path $edge)) {
    $edge = "C:\Program Files\Microsoft\Edge\Application\msedge.exe"
}
if (-not (Test-Path $edge)) {
    throw "Microsoft Edge est introuvable. Ouvrez index.html puis utilisez « Imprimer > Enregistrer en PDF »."
}

# Créer une copie sans le pied de page (le CSS d'impression ne le masque pas
# de façon fiable dans le moteur d'impression de Chromium/Edge).
$contenu = Get-Content $html -Raw -Encoding UTF8
$contenu = [regex]::Replace($contenu, '(?s)<footer>.*?</footer>', '')
Set-Content $temporaire $contenu -Encoding UTF8

$profil = Join-Path $env:TEMP ("guide-git-pdf-" + [guid]::NewGuid().ToString("N"))
if (Test-Path $pdf) { Remove-Item $pdf -Force }

try {
    & $edge --headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=10000 `
        --user-data-dir="$profil" --print-to-pdf="$pdf" `
        ("file:///" + ($temporaire -replace "\\", "/")) 2>$null

    # Edge peut rendre la main avant d'avoir fini d'écrire le PDF.
    $limite = (Get-Date).AddSeconds(60)
    while (-not (Test-Path $pdf) -and (Get-Date) -lt $limite) {
        Start-Sleep -Milliseconds 500
    }

    if (Test-Path $pdf) {
        Write-Host "PDF    : Guide_Git_GitHub_Debutant.pdf"
    }
    else {
        throw "La génération du PDF a échoué."
    }
}
finally {
    Remove-Item $temporaire -Force -ErrorAction SilentlyContinue
    Remove-Item $profil -Recurse -Force -ErrorAction SilentlyContinue
}
