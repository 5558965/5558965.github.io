# Script de renommage des fichiers images avec espaces
# Corrige les 6 fichiers identifiés dans l'audit

Write-Host "🖼️  Renommage des fichiers images problématiques..." -ForegroundColor Cyan

$renames = @(
    @{Old="titok_video .png.webp"; New="titok_video.png.webp"},
    @{Old="Instagram_video .png.webp"; New="instagram_video.png.webp"},
    @{Old="whatsapp_video .png.webp"; New="whatsapp_video.png.webp"},
    @{Old="Larry Page.png.webp"; New="larry-page.png.webp"},
    @{Old="Mark Zuckerberg.png.webp"; New="mark-zuckerberg.png.webp"},
    @{Old="Développement & Projets.webp"; New="development-projects.webp"}
)

$count = 0
$webpPath = "images\webp"

foreach ($rename in $renames) {
    $oldPath = Join-Path $webpPath $rename.Old
    $newPath = Join-Path $webpPath $rename.New
    
    if (Test-Path $oldPath) {
        Rename-Item -Path $oldPath -NewName $rename.New -Force
        Write-Host "  ✓ Renommé: $($rename.Old) → $($rename.New)" -ForegroundColor Green
        $count++
    } else {
        Write-Host "  ⚠ Fichier introuvable: $($rename.Old)" -ForegroundColor Yellow
    }
}

Write-Host "`n✅ $count fichiers renommés avec succès!" -ForegroundColor Green
Write-Host "📋 Prochaine étape: Mettre à jour les références dans index-en.html" -ForegroundColor Cyan
