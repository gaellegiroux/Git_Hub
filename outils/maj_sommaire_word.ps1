# Met à jour le sommaire (table des matières) du document Word et enregistre.
# À lancer après avoir régénéré le .docx avec python outils/construire.py.
# Usage : powershell -ExecutionPolicy Bypass -File outils/maj_sommaire_word.ps1

$ErrorActionPreference = "Stop"
$racine = Split-Path -Parent $PSScriptRoot
$docx = Join-Path $racine "Guide_Git_GitHub_Debutant.docx"

if (-not (Test-Path $docx)) {
    throw "Fichier introuvable : $docx. Lancez d'abord python outils/construire.py"
}

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0

try {
    $document = $word.Documents.Open($docx, $false, $false)

    if ($document.TablesOfContents.Count -gt 0) {
        $document.TablesOfContents.Item(1).Update() | Out-Null
        $document.Save()
        Write-Host "Sommaire Word mis à jour."
    }
    else {
        Write-Host "Aucun sommaire trouvé : rien à faire."
    }

    $document.Close($false)
}
finally {
    $word.Quit()
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($word) | Out-Null
}
