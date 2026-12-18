# 📄 CV Professionnel - Claver Kouakou Kouame

Ce dossier contient les versions professionnelles du CV en différents formats optimisés pour différents usages.

---

## 📦 Fichiers Disponibles

### 1. **CV-Claver-Kouakou-2026.docx** (Microsoft Word)
- ✅ **Format:** DOCX éditable
- ✅ **Usage:** Candidatures nécessitant modification
- ✅ **Compatible:** Microsoft Word, Google Docs, LibreOffice
- ✅ **ATS-Optimized:** Passe les filtres automatiques des recruteurs
- ✅ **Taille:** ~38 KB

**Quand l'utiliser:**
- Envoi par email aux recruteurs
- Upload sur LinkedIn (format Word)
- Plateformes d'emploi (Indeed, JobStreet, etc.)
- Candidatures nécessitant adaptation

---

### 2. **CV-Claver-Kouakou-2026.md** (Markdown)
- ✅ **Format:** Markdown (texte structuré)
- ✅ **Usage:** Version source, conversion, GitHub
- ✅ **Compatible:** Éditeurs de texte, GitHub, VSCode
- ✅ **Facilement convertible:** PDF, HTML, DOCX via Pandoc

**Quand l'utiliser:**
- Publication sur GitHub/GitLab
- Conversion personnalisée (Pandoc, etc.)
- Documentation technique
- Version contrôle (Git)

---

### 3. **cv.html** (HTML Interactif)
- ✅ **Format:** HTML5 + CSS3 moderne
- ✅ **Usage:** Portfolio en ligne, consultation web
- ✅ **Features:** Design responsive, animations, optimisé impression
- ✅ **Compatible:** Tous navigateurs modernes
- ✅ **Peut être hébergé:** Vercel, Netlify, GitHub Pages

**Quand l'utiliser:**
- Ajout au portfolio web
- Partage via lien web
- Impression PDF depuis navigateur (Ctrl+P)
- Présentation interactive

---

## 🎯 Comparaison des Formats

| Format | Éditable | ATS-Friendly | Web | Print | Taille |
|--------|----------|--------------|-----|-------|--------|
| **DOCX** | ✅ Oui | ✅ Excellent | ❌ Non | ✅ Oui | 38 KB |
| **Markdown** | ✅ Oui | ✅ Bon | ❌ Non | ⚠️ Conversion | 15 KB |
| **HTML** | ⚠️ Code | ❌ Non | ✅ Excellent | ✅ Oui | 25 KB |

---

## 📋 Contenu du CV

### Sections Incluses (Toutes versions)

1. **En-tête Professionnel**
   - Nom complet
   - Titre professionnel
   - Contact complet (Email, Téléphone, Localisation)
   - Liens sociaux (Portfolio, LinkedIn, GitHub)

2. **Profil Professionnel**
   - Résumé 5 ans d'expérience
   - Spécialisations (React, Laravel, AWS, DevOps)
   - Compétences clés en badges

3. **Expérience Professionnelle** (2 postes)
   - **AELITE TECHNOLOGY** (Sept 2021 - Présent)
     - 8 réalisations chiffrées
     - Technologies détaillées
   - **Freelance** (Jan 2019 - Août 2021)
     - 5 réalisations chiffrées
     - Technologies détaillées

4. **Formation**
   - Licence Réseaux et Systèmes (IFRI, 2017-2019)
   - BTS Maintenance Réseau (IFRI, 2015-2017)

5. **Certifications** (5)
   - AWS Solutions Architect Associate (2024)
   - Docker Certified Associate (2023)
   - React Advanced Patterns (2023)
   - DevOps Engineering (2022)
   - Laravel Professional (2021)

6. **Projets Marquants** (3-4 projets avec résultats)
   - E-Commerce Multi-Vendeurs (10,000+ utilisateurs)
   - Dashboard Analytics Temps Réel (100K événements/sec)
   - Infrastructure Cloud AWS (40% réduction coûts)

7. **Compétences Techniques** (4 catégories)
   - Front-End (React, TypeScript, Tailwind, etc.)
   - Back-End (Laravel, Node.js, REST API, etc.)
   - DevOps & Cloud (AWS, Docker, Kubernetes, CI/CD)
   - Databases (MySQL, PostgreSQL, MongoDB, Redis)

8. **Langues**
   - Français (Natif)
   - Anglais (Professionnel B2)

9. **Centres d'Intérêt**
   - Open Source, Veille Tech, Mentorat, Blog, Sports

---

## 🚀 Comment Utiliser

### Pour Candidatures Classiques (Recommandé: DOCX)

1. **Télécharger** `CV-Claver-Kouakou-2026.docx`
2. **Ouvrir** avec Microsoft Word ou Google Docs
3. **Personnaliser** si nécessaire (objectif spécifique, etc.)
4. **Envoyer** par email ou upload sur plateforme

### Pour Portfolio Web (Recommandé: HTML)

1. **Copier** `cv.html` dans votre dossier `/docs/`
2. **Ajouter lien** dans `index.html`:
   ```html
   <a href="docs/cv.html" target="_blank">Voir mon CV</a>
   ```
3. **Ou créer bouton téléchargement**:
   ```html
   <a href="docs/CV-Claver-Kouakou-2026.docx" download>
       <i class="fas fa-download"></i> Télécharger CV
   </a>
   ```

### Pour Conversion PDF depuis HTML

1. **Ouvrir** `cv.html` dans navigateur (Chrome/Edge)
2. **Imprimer** (Ctrl+P / Cmd+P)
3. **Choisir** "Enregistrer en PDF"
4. **Ajuster** les marges si nécessaire
5. **Enregistrer** `CV-Claver-Kouakou-2026.pdf`

### Pour Conversion Markdown → PDF/DOCX

Avec **Pandoc** (nécessite installation):

```bash
# MD → PDF
pandoc CV-Claver-Kouakou-2026.md -o CV-Output.pdf --pdf-engine=xelatex

# MD → DOCX
pandoc CV-Claver-Kouakou-2026.md -o CV-Output.docx

# MD → HTML
pandoc CV-Claver-Kouakou-2026.md -o CV-Output.html --standalone
```

---

## ✅ Checklist Avant Envoi

- [ ] Vérifier que toutes les informations sont à jour
- [ ] Vérifier l'orthographe et grammaire
- [ ] Tester l'ouverture du fichier (DOCX)
- [ ] Vérifier que les liens fonctionnent (HTML)
- [ ] Adapter l'objectif si nécessaire
- [ ] Nommer le fichier clairement: `CV-Claver-Kouakou-{Poste}-2026.docx`
- [ ] Envoyer en PDF si demandé (depuis HTML ou DOCX)

---

## 🎨 Personnalisation

### Modifier les Couleurs (HTML)

Dans `cv.html`, chercher les variables CSS (ligne ~30):

```css
:root {
    --primary-color: #2563eb;      /* Bleu principal */
    --accent-color: #d82c2e;       /* Rouge accent */
    --dark: #1e293b;               /* Texte sombre */
    --secondary-color: #64748b;    /* Gris secondaire */
}
```

### Modifier le Contenu (DOCX)

1. Ouvrir avec Microsoft Word
2. Éditer directement le texte
3. Conserver le formatage existant
4. Enregistrer sous nouveau nom si version modifiée

### Régénérer le DOCX

Si besoin de régénérer depuis le script Python:

```bash
cd c:\Users\abdou\Portfolio
python scripts/generate-cv-docx.py
```

---

## 📊 Statistiques du CV

- **Sections:** 9 sections complètes
- **Expériences:** 2 postes (5 ans total)
- **Certifications:** 5 certifications reconnues
- **Projets:** 3 projets détaillés avec métriques
- **Compétences:** 40+ technologies listées
- **Langues:** 2 langues (FR natif, EN B2)
- **Réalisations chiffrées:** 15+ métriques quantifiables

---

## 🔄 Mises à Jour

**Version actuelle:** 2.0 - 2026 Edition  
**Dernière mise à jour:** {{ DATE }}  
**Prochaine révision:** Trimestrielle (Mars/Juin/Sept/Déc)

### Historique des Versions

- **v2.0 (2026):** Version complète avec 3 formats (DOCX, MD, HTML)
- **v1.5 (2025):** Ajout certifications AWS + projets DevOps
- **v1.0 (2024):** Première version professionnelle

---

## 💡 Conseils Professionnels

### Pour ATS (Applicant Tracking Systems)

✅ **À FAIRE:**
- Utiliser format DOCX (meilleure compatibilité)
- Éviter tableaux complexes
- Utiliser titres de sections standards
- Lister compétences clés en mots-clés
- Quantifier réalisations avec chiffres

❌ **À ÉVITER:**
- Images ou graphiques dans DOCX
- Polices non-standard
- En-têtes/pieds de page complexes
- Colonnes multiples non-standard
- Texte dans images/graphiques

### Pour Recruteurs Humains

✅ **Points forts à mettre en avant:**
- **40% réduction** du temps de déploiement
- **60% amélioration** de performance
- **10,000+ utilisateurs** (projet e-commerce)
- **99.9% disponibilité** (SLA respecté)
- **5 certifications** reconnues industrie

---

## 📞 Contact

Pour toute question sur le CV ou candidature:

- **Email:** kouameclaver77@gmail.com
- **Téléphone:** +225 07 03 36 02 84
- **LinkedIn:** [claver-kouakou-kouame](https://www.linkedin.com/in/claver-kouakou-kouame)
- **Portfolio:** [https://5558965-github-io.vercel.app](https://5558965-github-io.vercel.app)

---

## 📄 Licence

© 2026 Claver Kouakou Kouame - Tous droits réservés  
Ce CV est destiné à un usage professionnel uniquement.

---

**Bonne chance dans vos candidatures ! 🚀**
