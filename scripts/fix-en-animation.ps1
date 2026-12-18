# Script pour copier l'animation des compétences de FR vers EN

Write-Host "🔧 Correction de l'animation dans index-en.html..." -ForegroundColor Cyan

# Lire le fichier FR
$frContent = Get-Content "index.html" -Raw -Encoding UTF8

# Extraire le script d'animation complet
$scriptStartMarker = '// Animation des compétences - VERSION ULTRA ROBUSTE'
$scriptStart = $frContent.IndexOf($scriptStartMarker)

if ($scriptStart -eq -1) {
    Write-Host "❌ Script d'animation introuvable dans index.html" -ForegroundColor Red
    exit 1
}

$scriptEnd = $frContent.IndexOf('})();', $scriptStart) + 5
$fullScript = $frContent.Substring($scriptStart, $scriptEnd - $scriptStart)

Write-Host "✅ Script extrait: $($fullScript.Length) caractères" -ForegroundColor Green

# Lire le fichier EN
$enContent = Get-Content "index-en.html" -Raw -Encoding UTF8

# Trouver le vieux script dans EN
$oldScriptStart = $enContent.IndexOf('// Animation des pourcentages au scroll')

if ($oldScriptStart -eq -1) {
    Write-Host "⚠️  Ancien script introuvable, recherche alternative..." -ForegroundColor Yellow
    $oldScriptStart = $enContent.IndexOf('<script>')
    if ($oldScriptStart -gt 28000) { # Après la section skills
        $oldScriptStart = $enContent.IndexOf('document.addEventListener', $oldScriptStart)
    }
}

# Trouver où se termine le script EN (souvent tronqué)
$oldScriptEnd = $enContent.IndexOf('</script>', $oldScriptStart)

if (($oldScriptEnd -eq -1) -or ($oldScriptEnd -gt ($enContent.Length - 1000))) {
    Write-Host "⚠️  Fichier EN tronqué détecté" -ForegroundColor Yellow
    # Chercher juste avant </section> de skills
    $oldScriptEnd = $enContent.IndexOf('</section>', $oldScriptStart)
}

# Remplacer
$before = $enContent.Substring(0, $oldScriptStart)
$after = ""

if (($oldScriptEnd -ne -1) -and ($oldScriptEnd -lt $enContent.Length)) {
    $after = $enContent.Substring($oldScriptEnd)
    if ($after.StartsWith('</script>')) {
        $after = $after.Substring(9) # Enlever </script>
    }
}

$newContent = $before + $fullScript + "`n</script>" + $after

# Sauvegarder
$newContent | Out-File "index-en.html" -Encoding UTF8 -NoNewline

Write-Host "✅ Fichier index-en.html mis à jour!" -ForegroundColor Green
Write-Host "📊 Taille avant: $($enContent.Length) caractères" -ForegroundColor Gray
Write-Host "📊 Taille après: $($newContent.Length) caractères" -ForegroundColor Gray
