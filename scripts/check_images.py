import os
import re

# Lire tous les fichiers HTML
html_files = ['index.html', 'index-en.html', '404.html']
used_images = set()

for html_file in html_files:
    if os.path.exists(html_file):
        with open(html_file, 'r', encoding='utf-8') as f:
            content = f.read()
            # Trouver toutes les références d'images
            img_refs = re.findall(r'(?:src|srcset)="images/([^"]+)"', content)
            img_refs += re.findall(r'(?:src|srcset)="images/webp/([^"]+)"', content)
            used_images.update(img_refs)

print(f"Total used images: {len(used_images)}\n")

# Lister tous les fichiers dans images/
all_images = set()
for root, dirs, files in os.walk('images'):
    for file in files:
        rel_path = os.path.relpath(os.path.join(root, file), 'images')
        # Normaliser le chemin pour Windows
        rel_path = rel_path.replace('\\', '/')
        all_images.add(rel_path)

print(f"Total image files: {len(all_images)}\n")

# Trouver les fichiers non utilisés
unused = all_images - used_images

if unused:
    print(f"Unused images ({len(unused)}):")
    for img in sorted(unused):
        filepath = os.path.join('images', img.replace('/', '\\'))
        size = os.path.getsize(filepath)
        print(f"  - {img} ({size:,} bytes)")
else:
    print("All images are used!")
