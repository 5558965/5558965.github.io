#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Correction finale des espaces dans les noms de fichiers
"""

import re

print("=" * 80)
print("CORRECTION DES ESPACES DANS LES NOMS DE FICHIERS")
print("=" * 80)

# Corrections à appliquer dans index.html
corrections_fr = {
    'Instagram_video .png.jpeg': 'instagram_video.jpeg',
    'Larry Page.png.jpeg': 'larry-page.jpeg',
    'Mark Zuckerberg.png.jpeg': 'mark-zuckerberg.jpeg',
    'titok_video .png.jpeg': 'titok_video.jpeg',
    'whatsapp_video .png.jpeg': 'whatsapp_video.jpeg',
}

# Corrections dans index-en.html pour Devops (casse)
corrections_en = {
    'Devops.png': 'devops.png',
    'webp/Devops.webp': 'webp/devops.webp',
}

# Traiter index.html
print("\n1. CORRECTIONS index.html")
print("-" * 80)

with open('index.html', 'r', encoding='utf-8') as f:
    content_fr = f.read()

original_fr = content_fr
changes_fr = 0

for old, new in corrections_fr.items():
    count = content_fr.count(old)
    if count > 0:
        content_fr = content_fr.replace(old, new)
        changes_fr += count
        print(f"✓ {old} -> {new} ({count}x)")

if content_fr != original_fr:
    with open('index.html', 'w', encoding='utf-8', newline='') as f:
        f.write(content_fr)
    print(f"\n✓ Total: {changes_fr} corrections appliquées")
else:
    print("= Aucun changement nécessaire")

# Traiter index-en.html
print("\n2. CORRECTIONS index-en.html")
print("-" * 80)

with open('index-en.html', 'r', encoding='utf-8') as f:
    content_en = f.read()

original_en = content_en
changes_en = 0

for old, new in corrections_en.items():
    count = content_en.count(old)
    if count > 0:
        content_en = content_en.replace(old, new)
        changes_en += count
        print(f"✓ {old} -> {new} ({count}x)")

if content_en != original_en:
    with open('index-en.html', 'w', encoding='utf-8', newline='') as f:
        f.write(content_en)
    print(f"\n✓ Total: {changes_en} corrections appliquées")
else:
    print("= Aucun changement nécessaire")

print("\n" + "=" * 80)
print("TERMINÉ!")
print("=" * 80)
