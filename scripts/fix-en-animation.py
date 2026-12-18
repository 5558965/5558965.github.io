#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script pour copier l'animation des compétences de FR vers EN
"""

print("🔧 Correction de l'animation dans index-en.html...")

# Lire le fichier FR
with open('index.html', 'r', encoding='utf-8') as f:
    fr_content = f.read()

# Extraire le script d'animation complet
script_start_marker = '// Animation des compétences - VERSION ULTRA ROBUSTE'
script_start = fr_content.find(script_start_marker)

if script_start == -1:
    print("❌ Script d'animation introuvable dans index.html")
    exit(1)

script_end = fr_content.find('})();', script_start) + 5
full_script = fr_content[script_start:script_end]

print(f"✅ Script extrait: {len(full_script)} caractères")

# Lire le fichier EN
with open('index-en.html', 'r', encoding='utf-8') as f:
    en_content = f.read()

# Trouver le vieux script dans EN
old_script_start = en_content.find('// Animation des pourcentages au scroll')

if old_script_start == -1:
    print("⚠️  Ancien script introuvable, utilisation alternative...")
    # Chercher après "Animation des pourcentages"
    old_script_start = en_content.find('Animation des pourcentages')
    if old_script_start != -1:
        # Remonter jusqu'au début du commentaire
        while old_script_start > 0 and en_content[old_script_start - 1] != '\n':
            old_script_start -= 1

# Trouver document.get (fin tronquée)
truncated_end = en_content.find('document.get')
if truncated_end != -1:
    print(f"⚠️  Fichier tronqué détecté à la position {truncated_end}")
    # Prendre tout jusqu'à ce point
    before = en_content[:old_script_start]
    after = '\n</script>\n    </section>'  # Fermer proprement
else:
    # Chercher </script>
    old_script_end = en_content.find('</script>', old_script_start)
    if old_script_end == -1:
        print("❌ Fin de script introuvable")
        before = en_content[:old_script_start]
        after = '\n</script>\n    </section>'
    else:
        before = en_content[:old_script_start]
        after = en_content[old_script_end:]

# Construire le nouveau contenu
new_content = before + full_script + after

# Sauvegarder
with open('index-en.html', 'w', encoding='utf-8') as f:
    f.write(new_content)

print("✅ Fichier index-en.html mis à jour!")
print(f"📊 Taille avant: {len(en_content)} caractères")
print(f"📊 Taille après: {len(new_content)} caractères")
print(f"📈 Différence: {len(new_content) - len(en_content):+d} caractères")
