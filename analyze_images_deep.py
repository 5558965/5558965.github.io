import os
import re
from collections import defaultdict

print("=" * 80)
print("ANALYSE APPROFONDIE DES IMAGES - RAPPORT COMPLET")
print("=" * 80)

# Fonction pour extraire toutes les références d'images
def extract_image_refs(filepath):
    refs = []
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            # Trouver toutes les références src et srcset
            src_matches = re.findall(r'src="images/([^"]+)"', content)
            srcset_matches = re.findall(r'srcset="images/([^"]+)"', content)
            refs.extend(src_matches)
            refs.extend(srcset_matches)
    except Exception as e:
        print(f"Erreur lecture {filepath}: {e}")
    return refs

# Analyser chaque fichier HTML
html_files = ['index.html', 'index-en.html', '404.html']
all_refs = defaultdict(list)

print("\n1. RÉFÉRENCES D'IMAGES PAR FICHIER HTML")
print("-" * 80)

for html_file in html_files:
    if os.path.exists(html_file):
        refs = extract_image_refs(html_file)
        all_refs[html_file] = refs
        print(f"\n{html_file}: {len(refs)} références")
        # Compter les références uniques
        unique_refs = set(refs)
        print(f"  - Références uniques: {len(unique_refs)}")

# Lister tous les fichiers images présents
print("\n\n2. FICHIERS IMAGES PRÉSENTS SUR LE DISQUE")
print("-" * 80)

existing_files = set()
for root, dirs, files in os.walk('images'):
    for file in files:
        rel_path = os.path.relpath(os.path.join(root, file), 'images')
        rel_path = rel_path.replace('\\', '/')
        existing_files.add(rel_path)

print(f"\nTotal fichiers: {len(existing_files)}")
print("\nFichiers par extension:")
extensions = defaultdict(list)
for f in existing_files:
    ext = os.path.splitext(f)[1]
    extensions[ext].append(f)

for ext, files in sorted(extensions.items()):
    print(f"  {ext}: {len(files)} fichiers")

# Trouver les références cassées
print("\n\n3. IMAGES RÉFÉRENCÉES MAIS MANQUANTES (CASSÉES)")
print("-" * 80)

all_referenced = set()
for refs in all_refs.values():
    all_referenced.update(refs)

missing_images = all_referenced - existing_files

if missing_images:
    print(f"\n⚠️ TROUVÉ {len(missing_images)} IMAGES CASSÉES:\n")
    for img in sorted(missing_images):
        # Trouver dans quels fichiers HTML cette image est référencée
        in_files = []
        for html, refs in all_refs.items():
            if img in refs:
                count = refs.count(img)
                in_files.append(f"{html} ({count}x)")
        print(f"  ❌ {img}")
        print(f"     Référencée dans: {', '.join(in_files)}")
        
        # Suggérer des fichiers similaires qui existent
        img_name = os.path.basename(img).lower()
        suggestions = [f for f in existing_files if img_name in f.lower() or f.lower() in img_name]
        if suggestions:
            print(f"     Fichiers similaires trouvés: {', '.join(suggestions[:3])}")
        print()
else:
    print("✅ Aucune image cassée trouvée!")

# Analyser les problèmes potentiels
print("\n\n4. PROBLÈMES POTENTIELS DÉTECTÉS")
print("-" * 80)

problems = []

# Vérifier les espaces dans les noms de fichiers
files_with_spaces = [f for f in existing_files if ' ' in f]
if files_with_spaces:
    problems.append(f"⚠️ {len(files_with_spaces)} fichiers avec espaces dans le nom")
    print(f"\n⚠️ Fichiers avec espaces ({len(files_with_spaces)}):")
    for f in files_with_spaces[:10]:
        print(f"  - {f}")
    if len(files_with_spaces) > 10:
        print(f"  ... et {len(files_with_spaces) - 10} autres")

# Vérifier les doubles extensions
double_ext_pattern = re.compile(r'\.(png|jpg|jpeg)\.(png|jpg|jpeg|webp)$', re.I)
files_with_double_ext = [f for f in existing_files if double_ext_pattern.search(f)]
if files_with_double_ext:
    problems.append(f"⚠️ {len(files_with_double_ext)} fichiers avec double extension")
    print(f"\n⚠️ Fichiers avec double extension ({len(files_with_double_ext)}):")
    for f in files_with_double_ext:
        print(f"  - {f}")

# Vérifier les problèmes de casse
print("\n\n5. ANALYSE DE LA CASSE (Windows vs Linux)")
print("-" * 80)

case_issues = []
file_names_lower = {}

for f in existing_files:
    lower = f.lower()
    if lower in file_names_lower:
        case_issues.append((f, file_names_lower[lower]))
    else:
        file_names_lower[lower] = f

if case_issues:
    print(f"\n⚠️ Fichiers avec problèmes de casse ({len(case_issues)}):")
    for f1, f2 in case_issues:
        print(f"  - {f1} ⚠️ {f2}")
else:
    print("✅ Pas de problème de casse détecté")

# Vérifier la cohérence HTML
print("\n\n6. COHÉRENCE ENTRE HTML")
print("-" * 80)

# Comparer les références entre index.html et index-en.html
if 'index.html' in all_refs and 'index-en.html' in all_refs:
    fr_refs = set(all_refs['index.html'])
    en_refs = set(all_refs['index-en.html'])
    
    only_fr = fr_refs - en_refs
    only_en = en_refs - fr_refs
    
    print(f"\nImages uniquement en FR: {len(only_fr)}")
    if only_fr and len(only_fr) <= 10:
        for img in sorted(only_fr):
            print(f"  - {img}")
    
    print(f"\nImages uniquement en EN: {len(only_en)}")
    if only_en and len(only_en) <= 10:
        for img in sorted(only_en):
            print(f"  - {img}")

print("\n" + "=" * 80)
print("FIN DE L'ANALYSE")
print("=" * 80)
