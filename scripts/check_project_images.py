import os
import re

html_file = 'index.html'
with open(html_file, 'r', encoding='utf-8') as f:
    content = f.read()

# Trouver tous les projets avec leurs images
pattern = r'<h5 class="proj-title">([^<]+)</h5>.*?src="images/([^"]+)"'
matches = re.findall(pattern, content, re.DOTALL)

print("VÉRIFICATION DE TOUTES LES IMAGES DE PROJETS")
print("=" * 80)
print()

issues = []

for title, image in matches:
    image_path = os.path.join('images', image.replace('/', os.sep))
    exists = os.path.exists(image_path)
    
    status = "✓" if exists else "✗"
    color = "\033[92m" if exists else "\033[91m"
    reset = "\033[0m"
    
    print(f"{color}{status}{reset} {title}")
    print(f"    Image: {image}")
    
    if exists:
        size = os.path.getsize(image_path)
        print(f"    Taille: {size:,} bytes ({size/1024:.1f} KB)")
        
        # Vérifier si l'image est trop grande
        if size > 1000000:  # > 1 MB
            issues.append(f"{title}: Image trop grande ({size/1024/1024:.2f} MB)")
            print(f"    ⚠️ IMAGE TRÈS GRANDE!")
        elif size < 1000:  # < 1 KB
            issues.append(f"{title}: Image trop petite ({size} bytes)")
            print(f"    ⚠️ IMAGE TRÈS PETITE (possiblement corrompue)")
    else:
        issues.append(f"{title}: Image manquante ({image})")
    
    print()

if issues:
    print("\n" + "=" * 80)
    print("PROBLÈMES DÉTECTÉS:")
    print("=" * 80)
    for issue in issues:
        print(f"  - {issue}")
else:
    print("✓ Toutes les images sont OK!")
