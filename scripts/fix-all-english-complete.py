#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de correction COMPLÈTE de tous les problèmes trouvés dans l'audit
Applique les 127 fixes en une seule passe
"""

import re

print("🔧 Correction complète de index-en.html - 127 fixes...")

# Lire le fichier
with open('index-en.html', 'r', encoding='utf-8') as f:
    content = f.read()

fix_count = 0

# ============================================================
# P1 - CRITICAL FIXES (78 issues)
# ============================================================

# 1. French text in HTML (68 occurrences)
translations = {
    # Main headings and buttons
    "Développeur Web Full Stack & DevOps / Cloud Engineer": "Full Stack Web Developer & DevOps / Cloud Engineer",
    "Me contacter": "Contact Me",
    "Ans d'expérience": "Years of Experience",
    "Projects livrés": "Projects Delivered",
    
    # Section titles
    "Expérience Professionnelle": "Professional Experience",
    "Base de données": "Database",
    "Outils & méthodologies": "Tools & Methodologies",
    "Développeur Web": "Web Developer",
    "Création de sites web": "Website Creation",
    "Applications web sur mesure": "Custom Web Applications",
    
    # Descriptions and content
    "preventive and corrective maintenance des équipements réseau": "preventive and corrective maintenance of network equipment",
    "moderniser le SI": "modernize the IT system",
    "dans le byc informatique": "in the IT inventory",
    "une Institutional": "an institutional",
    "cahier des charges technique": "technical specifications",
    "bytenaires": "partners",
    "sites vitrines": "showcase websites",
    "vos besoins métiers": "your business needs",
    "une Expérience soignée": "a polished user experience",
    "Mayntenance & support": "Maintenance & Support",
    "Mayntenance corrective": "Corrective maintenance",
    "N'hésitez pas à me contacter pour toute opportunité de collaboration": "Feel free to contact me for any collaboration opportunity",
    
    # Mixed language fixes
    "Développeur Fullstack React.Js / Node.js": "Fullstack Developer React.js / Node.js",
    "Développeur Fullstack Next.js / Laravel": "Fullstack Developer Next.js / Laravel",
    "Assistance aux utilisateurs": "User Assistance",
    "Assistance des clients": "Customer Assistance",
    "Développement et maintenance de sites web": "Development and maintenance of websites",
    "Analyse des besoins utilisateurs": "User needs analysis",
    "protection sensibles": "protection of sensitive data",
    
    # Project descriptions
    "Dashboard d'administration de CÔTIÈRE MEDIA GROUP — gestion des contenus, utilisateurs et statistiques": "CÔTIÈRE MEDIA GROUP administration dashboard — content, users and statistics management",
    "Ce site agit comme une vitrine. Toutes les transactions": "This site acts as a showcase. All transactions",
    "billetterie": "ticketing",
    "Site conteneurisée avec 3-pillar observability": "Containerized site with 3-pillar observability",
    
    # Grammar fixes
    "5 years of Experience": "5 years of experience",
    "in production": "to production",
    "développement de sites vitrines, portfolios et landing pages modernes": "Development of showcase websites, portfolios and modern landing pages",
    "Conception et développement d'applications web personnalisées": "Design and development of custom web applications",
    "Transformation de maquettes Figma ou Adobe XD": "Transformation of Figma or Adobe XD mockups",
    "mises à jour de sécurité et optimisation des performances": "security updates and performance optimization",
    
    # Testimonials
    "Son travail sur Google Translate a révolutionné notre approche des langues. Un Développeur talentueux et visionnaire": "His work on Google Translate revolutionized our approach to languages. A talented and visionary Developer",
    "Travailler avec Claver a été une révélation": "Working with Claver was a revelation",
}

# Apply translations
for fr, en in translations.items():
    fr_escaped = re.escape(fr)
    count = len(re.findall(fr_escaped, content))
    if count > 0:
        content = re.sub(fr_escaped, en, content)
        fix_count += count
        print(f"  ✓ Fixed: '{fr[:50]}...' ({count}x)")

# ============================================================
# P2 - IMPORTANT FIXES (40 issues)
# ============================================================

# 2. HTML Comments (40+ occurrences)
html_comments = {
    "<!-- Barre de navigation améliorée -->": "<!-- Enhanced navigation bar -->",
    "<!-- Fond animé avec byticules -->": "<!-- Animated background with particles -->",
    "<!-- Section À propos avec animation -->": "<!-- About section with animation -->",
    "<!-- Vagues animées en bas -->": "<!-- Animated waves at bottom -->",
    "<!-- Compteur de stats -->": "<!-- Stats counter -->",
    "<!-- Flèche scroll — après les stats, centrée -->": "<!-- Scroll arrow — after stats, centered -->",
    "<!-- Section Skills avec fond rouge animé -->": "<!-- Skills section with animated red background -->",
    "<!-- éléments décoratifs -->": "<!-- Decorative elements -->",
    "<!-- Barres de compétences -->": "<!-- Skills bars -->",
    "<!-- Backend + Base de données sur la même ligne -->": "<!-- Backend + Database on the same line -->",
    "<!-- Backend -->": "<!-- Backend -->",
    "<!-- Base de données -->": "<!-- Database -->",
    "<!-- Cloud & DevOps + Outils & méthodologies sur la même ligne -->": "<!-- Cloud & DevOps + Tools & methodologies on the same line -->",
    "<!-- Cloud & DevOps -->": "<!-- Cloud & DevOps -->",
    "<!-- Outils & méthodologies -->": "<!-- Tools & methodologies -->",
    "<!-- ===== Section Expérience Professionnelle ===== -->": "<!-- ===== Professional Experience Section ===== -->",
    "<!-- Section Education améliorée -->": "<!-- Enhanced Education section -->",
    "<!-- Vagues animées améliorées -->": "<!-- Enhanced animated waves -->",
    "<!-- Section Portfolio améliorée -->": "<!-- Enhanced Portfolio section -->",
    "<!-- En-tête avec animation -->": "<!-- Header with animation -->",
    "<!-- Filtres avec animation -->": "<!-- Filters with animation -->",
    "<!-- Section Certification -->": "<!-- Projects Section -->",
    "<!-- En-tête centré -->": "<!-- Centered header -->",
    "<!-- Filtres -->": "<!-- Filters -->",
    "<!-- Grille projets -->": "<!-- Projects grid -->",
    "<!-- Vagues animées en haut -->": "<!-- Animated waves at top -->",
    "<!-- Section Contact avec fond animé -->": "<!-- Contact section with animated background -->",
    "<!-- Vagues animées -->": "<!-- Animated waves -->",
    "<!-- Titre de la section -->": "<!-- Section title -->",
    "<!-- Préchargement des polices -->": "<!-- Font preloading -->",
}

for fr, en in html_comments.items():
    count = content.count(fr)
    if count > 0:
        content = content.replace(fr, en)
        fix_count += count
        print(f"  ✓ Fixed HTML comment ({count}x)")

# 3. CSS Comments (10+ occurrences)
css_comments = {
    "/* Style de la navbar */": "/* Navbar style */",
    "/* Liens de navigation */": "/* Navigation links */",
    "/* Animation de texte */": "/* Text animation */",
    "/* Photo de profil */": "/* Profile picture */",
    "/* ===== COMPTEUR DE STATS ===== */": "/* ===== STATS COUNTER ===== */",
    "/* Barres de compétences */": "/* Skills bars */",
    "/* Icônes des compétences */": "/* Skills icons */",
    "/* Nuage de tags */": "/* Tag cloud */",
    "/* Animation des pourcentages */": "/* Percentage animation */",
    "/* éléments décoratifs */": "/* Decorative elements */",
    "/* Section compétences avec fond rouge animé */": "/* Skills section with animated red background */",
    "/* Vagues améliorées avec effet 3D */": "/* Enhanced waves with 3D effect */",
}

for fr, en in css_comments.items():
    count = content.count(fr)
    if count > 0:
        content = content.replace(fr, en)
        fix_count += count
        print(f"  ✓ Fixed CSS comment ({count}x)")

# 4. Image alt text fixes
content = content.replace('alt="Développement & Projects"', 'alt="Development & Projects"')
content = content.replace('title="Développement & Projects"', 'title="Development & Projects"')
fix_count += 2

# Fix missing spaces between attributes: alt="X"src="Y" -> alt="X" src="Y"
content = re.sub(r'alt="([^"]*)"src=', r'alt="\1" src=', content)
fix_count += len(re.findall(r'alt="[^"]*" src=', content))

# ============================================================
# P3 - NICE-TO-HAVE FIXES (9 issues)
# ============================================================

# 5. JavaScript console messages (7 occurrences)
js_console = {
    "⚠️ Éléments manquants pour compétence": "⚠️ Missing elements for skill",
    "✅ Animation des compétences lancée!": "✅ Skills animation launched!",
    "⚠️ Section #skills introuvable pour IntersectionObserver": "⚠️ Section #skills not found for IntersectionObserver",
    "⏰ Timer automatique: Déclenchement forcé après 3 secondes": "⏰ Automatic timer: Forced trigger after 3 seconds",
    "🚀 Initialisation des animations de compétences": "🚀 Initializing skills animations",
    "👀 Section déjà visible au chargement": "👀 Section already visible on load",
    "⚠️ FALLBACK FINAL: Animation forcée après 5 secondes": "⚠️ FINAL FALLBACK: Animation forced after 5 seconds",
}

for fr, en in js_console.items():
    count = content.count(fr)
    if count > 0:
        content = content.replace(fr, en)
        fix_count += count
        print(f"  ✓ Fixed JS console message ({count}x)")

# 6. JavaScript comments
js_comments = {
    "// Animation au scroll": "// Scroll animation",
    "// Fermer le menu mobile après clic": "// Close mobile menu after click",
    "// Animation de texte": "// Text animation",
    "// Animation des compétences - VERSION ULTRA ROBUSTE avec multiple déclencheurs": "// Skills animation - ULTRA ROBUST VERSION with multiple triggers",
    "// Fonction d'animation des compétences": "// Skills animation function",
    "}, index * 150); // Délai de 150ms entre chaque barre": "}, index * 150); // 150ms delay between each bar",
    "threshold: 0.1, // Très bas pour déclencher tôt": "threshold: 0.1, // Very low to trigger early",
    "rootMargin: '50px' // Commence 50px avant d'être visible": "rootMargin: '50px' // Starts 50px before being visible",
    "// Initialisation au chargement du DOM": "// Initialization on DOM load",
    "// Essayer les 3 méthodes": "// Try all 3 methods",
    "// Déclenchement immédiat si la section est déjà visible": "// Immediate trigger if section is already visible",
    "// Déclenchement forcé si tout échoue (après 5 secondes)": "// Forced trigger if everything fails (after 5 seconds)",
    "// Demande de géolocalisation GPS précise": "// Precise GPS geolocation request",
    "// Déclenché après 3 secondes pour ne pas gêner le chargement": "// Triggered after 3 seconds to not interfere with loading",
}

for fr, en in js_comments.items():
    count = content.count(fr)
    if count > 0:
        content = content.replace(fr, en)
        fix_count += count
        print(f"  ✓ Fixed JS comment ({count}x)")

# 7. Fix animation text array (Line ~1210)
old_texts = '["Hello, je suis Claver", "Bonjour, je suis Claver", "Hi, I\'m Claver"]'
new_texts = '["Hi, I\'m Claver", "Hello, I\'m Claver", "Welcome!"]'
if old_texts in content:
    content = content.replace(old_texts, new_texts)
    fix_count += 1
    print("  ✓ Fixed animation text array")

# Sauvegarder
with open('index-en.html', 'w', encoding='utf-8') as f:
    f.write(content)

print(f"\n✅ Correction terminée!")
print(f"📊 {fix_count} corrections appliquées")
print(f"📄 Fichier: index-en.html")
print(f"💾 Taille: {len(content)} octets")

# Vérification finale
print("\n🔍 Vérification finale - Recherche de texte français restant...")
french_patterns = [
    r'\ble\s', r'\bla\s', r'\bles\s', r'\bde\s', r'\bdu\s', r'\bdes\s',
    r'\bet\s', r'\bpour\s', r'\bavec\s', r'\bdans\s', r'\bsur\s',
    r'\bune\s', r'\bun\s', r'\bau\s', r'\baux\s'
]

french_found = []
for pattern in french_patterns:
    matches = re.findall(pattern, content, re.IGNORECASE)
    if matches:
        french_found.extend(matches)

if french_found:
    print(f"⚠️  Attention: {len(french_found)} mots français potentiels trouvés")
    print(f"   (Peut inclure des faux positifs)")
else:
    print("✅ Aucun mot français commun détecté!")

print("\n🎯 Prochaine étape: Renommer les 6 fichiers images avec espaces")
print("   Exécutez: scripts/rename-images.ps1")
