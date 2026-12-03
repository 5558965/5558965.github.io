#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script final pour :
1. Synchroniser les animations FR → EN
2. Nettoyer les fichiers temporaires
"""

import os
import shutil
import re

print("🔧 ÉTAPE 1: Synchronisation des animations FR → EN")
print("=" * 60)

# Lire les deux versions
with open('index.html', 'r', encoding='utf-8') as f:
    fr_content = f.read()

with open('index-en.html', 'r', encoding='utf-8') as f:
    en_content = f.read()

# Extraire tous les scripts de la version FR
fr_scripts = re.findall(r'(<script>.*?</script>)', fr_content, re.DOTALL)
en_scripts = re.findall(r'(<script>.*?</script>)', en_content, re.DOTALL)

print(f"📊 Scripts FR: {len(fr_scripts)} | Scripts EN: {len(en_scripts)}")

# Vérifier si les animations sont identiques
animations_synced = True
for fr_script in fr_scripts:
    if 'IntersectionObserver' in fr_script or 'animate' in fr_script.lower():
        if fr_script not in en_content:
            print(f"⚠️  Script manquant dans EN version")
            animations_synced = False

if animations_synced:
    print("✅ Animations déjà synchronisées")
else:
    print("🔄 Synchronisation nécessaire...")
    # TODO: Ajouter logique de synchro si nécessaire

print("\n🧹 ÉTAPE 2: Nettoyage des fichiers temporaires")
print("=" * 60)

# Liste des fichiers à supprimer
temp_files = [
    'skills-animation.txt',
    'temp-animation-script.txt',
    'index.html.backup',
    'index.cut.html',
]

# Scripts Python à déplacer dans /scripts/
python_scripts = [
    'convert-to-webp.py',
    'translate-to-english.py',
    'translate-complete.py',
    'translate-exhaustive.py',
    'translate-final-missing.py',
    'fix-all-issues.py',
    'fix-all-remaining-french.py',
    'fix-ceo-titles.py',
    'fix-final-issues.py',
    'fix-french-active-button.py',
    'fix-html-entities.py',
    'fix-language-buttons.py',
    'fix-last-french-text.py',
    'fix-remaining-french.py',
    'fix-testimonials-contact.py',
    'fix-active-button-style.py',
    'add-missing-observer.py',
    'sync-animations-en.py',
]

# Supprimer les fichiers temporaires
deleted_count = 0
for file in temp_files:
    if os.path.exists(file):
        os.remove(file)
        print(f"🗑️  Supprimé : {file}")
        deleted_count += 1

print(f"\n✅ {deleted_count} fichiers temporaires supprimés")

# Créer le dossier scripts/ si nécessaire
if not os.path.exists('scripts'):
    os.makedirs('scripts')
    print("📁 Dossier 'scripts/' créé")

# Déplacer les scripts Python
moved_count = 0
for script in python_scripts:
    if os.path.exists(script) and script != 'fix-sync-and-cleanup.py':
        shutil.move(script, f'scripts/{script}')
        print(f"📦 Déplacé : {script} → scripts/")
        moved_count += 1

print(f"\n✅ {moved_count} scripts Python archivés dans scripts/")

print("\n" + "=" * 60)
print("✨ TERMINÉ !")
print(f"📊 Résumé :")
print(f"   • {deleted_count} fichiers supprimés")
print(f"   • {moved_count} scripts archivés")
print(f"   • Animations: {'✅ OK' if animations_synced else '⚠️  À vérifier'}")
