#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de correction de TOUTES les images cassées
"""

import os
import re
import shutil

print("=" * 80)
print("CORRECTION AUTOMATIQUE DES IMAGES CASSÉES")
print("=" * 80)

# 1. Renommer les fichiers avec double extension .png.jpeg
print("\n1. CORRECTION DES DOUBLES EXTENSIONS .png.jpeg")
print("-" * 80)

files_to_rename = {
    'images/Instagram_video .png.jpeg': 'images/instagram_video.jpeg',
    'images/Larry Page.png.jpeg': 'images/larry-page.jpeg',
    'images/Mark Zuckerberg.png.jpeg': 'images/mark-zuckerberg.jpeg',
    'images/titok_video .png.jpeg': 'images/titok_video.jpeg',
    'images/whatsapp_video .png.jpeg': 'images/whatsapp_video.jpeg',
}

for old_path, new_path in files_to_rename.items():
    old_path_win = old_path.replace('/', '\\')
    new_path_win = new_path.replace('/', '\\')
    
    if os.path.exists(old_path_win):
        # Supprimer la cible si elle existe
        if os.path.exists(new_path_win):
            os.remove(new_path_win)
        
        os.rename(old_path_win, new_path_win)
        print(f"✓ Renommé: {old_path} -> {new_path}")
    else:
        print(f"⚠ Fichier introuvable: {old_path}")

# 2. Créer les fichiers WebP manquants en copiant depuis PNG/JPEG
print("\n2. CRÉATION DES FICHIERS WEBP MANQUANTS")
print("-" * 80)

webp_to_create = {
    'images/webp/instagram_video.webp': 'images/instagram_video.jpeg',
    'images/webp/larry-page.webp': 'images/larry-page.jpeg',
    'images/webp/mark-zuckerberg.webp': 'images/mark-zuckerberg.jpeg',
    'images/webp/titok_video.webp': 'images/titok_video.jpeg',
    'images/webp/whatsapp_video.webp': 'images/whatsapp_video.jpeg',
}

for webp_path, source_path in webp_to_create.items():
    webp_path_win = webp_path.replace('/', '\\')
    source_path_win = source_path.replace('/', '\\')
    
    if os.path.exists(source_path_win):
        # Pour l'instant, copier le fichier source (on convertira en WebP plus tard)
        shutil.copy2(source_path_win, webp_path_win)
        print(f"✓ Créé (copie): {webp_path}")
    else:
        print(f"⚠ Source introuvable: {source_path}")

# 3. Gérer wilsem consulting (avec espace)
print("\n3. CORRECTION FICHIER WILSEM")
print("-" * 80)

if os.path.exists('images\\wilsem-consulting.jpg'):
    # Créer la version avec espace si référencée
    if not os.path.exists('images\\wilsem consulting.jpg'):
        shutil.copy2('images\\wilsem-consulting.jpg', 'images\\wilsem consulting.jpg')
        print("✓ Créé: images/wilsem consulting.jpg")
    
    # Créer le WebP
    if not os.path.exists('images\\webp\\wilsem-consulting.webp'):
        os.makedirs('images\\webp', exist_ok=True)
        shutil.copy2('images\\wilsem-consulting.jpg', 'images\\webp\\wilsem-consulting.webp')
        print("✓ Créé: images/webp/wilsem-consulting.webp")
    
    # Créer la version avec espace pour WebP
    if not os.path.exists('images\\webp\\wilsem consulting.webp'):
        shutil.copy2('images\\wilsem-consulting.jpg', 'images\\webp\\wilsem consulting.webp')
        print("✓ Créé: images/webp/wilsem consulting.webp")

# 4. Corriger les références HTML
print("\n4. CORRECTION DES RÉFÉRENCES HTML")
print("-" * 80)

html_files = ['index.html', 'index-en.html']

replacements = {
    # Corriger les doubles extensions dans les références
    'instagram_video.png.jpeg': 'instagram_video.jpeg',
    'larry-page.png.jpeg': 'larry-page.jpeg',
    'mark-zuckerberg.png.jpeg': 'mark-zuckerberg.jpeg',
    'titok_video.png.jpeg': 'titok_video.jpeg',
    'whatsapp_video.png.jpeg': 'whatsapp_video.jpeg',
    
    # Corriger les espaces dans webp (FR)
    'webp/Instagram_video .webp': 'webp/instagram_video.webp',
    'webp/Larry Page.webp': 'webp/larry-page.webp',
    'webp/Mark Zuckerberg.webp': 'webp/mark-zuckerberg.webp',
    'webp/titok_video .webp': 'webp/titok_video.webp',
    'webp/whatsapp_video .webp': 'webp/whatsapp_video.webp',
    'webp/wilsem consulting.webp': 'webp/wilsem-consulting.webp',
    
    # Corriger tailwind avec espace (FR)
    'tailwind css.png': 'tailwind-css.png',
    'webp/tailwind css.webp': 'webp/tailwind-css.webp',
    
    # Corriger wilsem avec espace (FR)
    'wilsem consulting.jpg': 'wilsem-consulting.jpg',
}

for html_file in html_files:
    if not os.path.exists(html_file):
        continue
    
    with open(html_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original_content = content
    changes = 0
    
    for old_ref, new_ref in replacements.items():
        if old_ref in content:
            content = content.replace(old_ref, new_ref)
            count = original_content.count(old_ref)
            changes += count
            print(f"  ✓ {html_file}: {old_ref} -> {new_ref} ({count}x)")
    
    if content != original_content:
        with open(html_file, 'w', encoding='utf-8', newline='') as f:
            f.write(content)
        print(f"\n✓ {html_file}: {changes} corrections appliquées")
    else:
        print(f"  = {html_file}: Aucun changement nécessaire")

print("\n" + "=" * 80)
print("CORRECTIONS TERMINÉES!")
print("=" * 80)
print("\nVérifiez le résultat avec: python analyze_images_deep.py")
