import re
import sys

def fix_html_file(filename):
    try:
        # Lire le fichier
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_length = len(content)
        
        # Compter les changements
        spacing_issues = len(re.findall(r'"src=', content))
        double_png = len(re.findall(r'\.png\.png', content))
        double_webp = len(re.findall(r'\.png\.webp', content))
        
        print(f"{filename}:")
        print(f"  - Spacing issues: {spacing_issues}")
        print(f"  - Double .png.png: {double_png}")
        print(f"  - Double .png.webp: {double_webp}")
        
        # Appliquer les corrections
        content = re.sub(r'"src=', '" src=', content)
        content = re.sub(r'\.png\.png', '.png', content)
        content = re.sub(r'\.png\.webp', '.webp', content)
        
        # Vérifier que le contenu n'a pas été tronqué
        if len(content) < original_length * 0.9:
            print(f"  ERROR: Content was truncated! Skipping write.")
            return False
        
        # Écrire le fichier
        with open(filename, 'w', encoding='utf-8', newline='') as f:
            f.write(content)
        
        print(f"  ✓ Fixed successfully ({len(content)} bytes)")
        return True
        
    except Exception as e:
        print(f"  ERROR: {e}")
        return False

# Traiter les fichiers
files = ['index.html', 'index-en.html', '404.html']
for filename in files:
    fix_html_file(filename)
