#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de génération de CV professionnel en format DOCX
Auteur: Claver Kouakou Kouame
Date: 2026
"""

from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from datetime import datetime

def add_hyperlink(paragraph, url, text):
    """Ajouter un hyperlien à un paragraphe"""
    part = paragraph.part
    r_id = part.relate_to(url, 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink', is_external=True)
    
    hyperlink = OxmlElement('w:hyperlink')
    hyperlink.set(qn('r:id'), r_id)
    
    new_run = OxmlElement('w:r')
    rPr = OxmlElement('w:rPr')
    
    # Style du lien
    color = OxmlElement('w:color')
    color.set(qn('w:val'), '0563C1')
    rPr.append(color)
    
    u = OxmlElement('w:u')
    u.set(qn('w:val'), 'single')
    rPr.append(u)
    
    new_run.append(rPr)
    new_run.text = text
    hyperlink.append(new_run)
    
    paragraph._p.append(hyperlink)
    return hyperlink

def set_cell_background(cell, color):
    """Définir la couleur de fond d'une cellule"""
    shading_elm = OxmlElement('w:shd')
    shading_elm.set(qn('w:fill'), color)
    cell._element.get_or_add_tcPr().append(shading_elm)

def create_cv():
    """Créer le document CV"""
    doc = Document()
    
    # Marges personnalisées
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(0.5)
        section.bottom_margin = Inches(0.5)
        section.left_margin = Inches(0.75)
        section.right_margin = Inches(0.75)
    
    # ========================================
    # EN-TÊTE
    # ========================================
    
    # Nom
    heading = doc.add_heading('CLAVER KOUAKOU KOUAME', level=1)
    heading.alignment = WD_ALIGN_PARAGRAPH.CENTER
    heading_format = heading.runs[0]
    heading_format.font.size = Pt(28)
    heading_format.font.bold = True
    heading_format.font.color.rgb = RGBColor(30, 41, 59)  # Dark slate
    
    # Titre professionnel
    subtitle = doc.add_paragraph('Développeur Web Full Stack & DevOps / Cloud Engineer')
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle_format = subtitle.runs[0]
    subtitle_format.font.size = Pt(14)
    subtitle_format.font.color.rgb = RGBColor(100, 116, 139)  # Gray
    
    # Ligne de séparation
    doc.add_paragraph('_' * 100)
    
    # Informations de contact
    contact_table = doc.add_table(rows=3, cols=2)
    contact_table.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    contacts = [
        ('📧 Email:', 'kouameclaver77@gmail.com', 'mailto:kouameclaver77@gmail.com'),
        ('📱 Téléphone:', '+225 07 03 36 02 84', 'tel:+22507033602'),
        ('📍 Localisation:', 'Abidjan, Côte d\'Ivoire', None),
        ('🌐 Portfolio:', 'https://5558965-github-io.vercel.app', 'https://5558965-github-io.vercel.app'),
        ('💼 LinkedIn:', 'claver-kouakou-kouame', 'https://www.linkedin.com/in/claver-kouakou-kouame'),
        ('💻 GitHub:', 'github.com/5558965', 'https://github.com/5558965'),
    ]
    
    row_idx = 0
    col_idx = 0
    for label, value, link in contacts:
        cell = contact_table.rows[row_idx].cells[col_idx]
        p = cell.paragraphs[0]
        
        # Label
        label_run = p.add_run(label + ' ')
        label_run.font.bold = True
        label_run.font.size = Pt(9)
        
        # Valeur
        if link:
            add_hyperlink(p, link, value)
            # Fallback si hyperlink ne marche pas
            value_run = p.add_run('')
        else:
            value_run = p.add_run(value)
            value_run.font.size = Pt(9)
        
        col_idx += 1
        if col_idx >= 2:
            col_idx = 0
            row_idx += 1
    
    doc.add_paragraph()
    
    # ========================================
    # PROFIL PROFESSIONNEL
    # ========================================
    
    section_heading = doc.add_heading('💼 PROFIL PROFESSIONNEL', level=2)
    section_heading.runs[0].font.color.rgb = RGBColor(216, 44, 46)  # Accent color
    section_heading.runs[0].font.size = Pt(16)
    
    profile_text = doc.add_paragraph()
    profile_text.add_run(
        'Développeur Full Stack avec 5 ans d\'expérience en conception et développement de sites web et applications. '
        'Spécialisé React.js/Next.js (front-end) et Laravel/Node.js (back-end). Expert en architecture cloud AWS, '
        'conteneurisation Docker, pipelines CI/CD automatisés (GitLab/GitHub Actions), observabilité 3-piliers '
        '(logs, métriques, traces), alerting SRE et tests de charge.'
    )
    profile_text.runs[0].font.size = Pt(10)
    
    # Compétences clés en badges
    skills_p = doc.add_paragraph()
    skills_p.add_run('Compétences clés: ').font.bold = True
    skills = ['React/Next.js', 'Laravel/Node.js', 'AWS Solutions Architect', 'Docker/Kubernetes', 'CI/CD', 'DevOps']
    skills_p.add_run(' • '.join(skills))
    skills_p.runs[1].font.color.rgb = RGBColor(37, 99, 235)
    
    doc.add_paragraph()
    
    # ========================================
    # EXPÉRIENCE PROFESSIONNELLE
    # ========================================
    
    section_heading = doc.add_heading('💼 EXPÉRIENCE PROFESSIONNELLE', level=2)
    section_heading.runs[0].font.color.rgb = RGBColor(216, 44, 46)
    section_heading.runs[0].font.size = Pt(16)
    
    # Expérience 1
    exp1_title = doc.add_paragraph()
    exp1_title.add_run('Développeur Web Full Stack & DevOps').bold = True
    exp1_title.runs[0].font.size = Pt(12)
    exp1_title.runs[0].font.color.rgb = RGBColor(30, 41, 59)
    
    exp1_company = doc.add_paragraph()
    exp1_company.add_run('AELITE TECHNOLOGY & SOLUTIONS').bold = True
    exp1_company.runs[0].font.color.rgb = RGBColor(216, 44, 46)
    
    exp1_meta = doc.add_paragraph()
    exp1_meta.add_run('📅 Septembre 2021 - Présent (3+ ans) | 📍 Abidjan, Côte d\'Ivoire')
    exp1_meta.runs[0].font.size = Pt(9)
    exp1_meta.runs[0].font.color.rgb = RGBColor(100, 116, 139)
    
    achievements1 = [
        'Conception et développement de 15+ applications web (React.js, Laravel, Node.js)',
        'Mise en place d\'infrastructures cloud AWS (EC2, S3, RDS, Lambda, CloudFront)',
        'Automatisation CI/CD avec GitLab CI/CD et GitHub Actions (déploiements automatisés)',
        'Conteneurisation complète avec Docker et orchestration Kubernetes',
        'Implémentation monitoring 3-piliers: Prometheus, Grafana, ELK Stack',
        'Réduction de 40% du temps de déploiement via pipelines automatisés',
        'Amélioration de 60% de la performance des applications via optimisation cloud',
        'Formation et mentorat de 8 développeurs juniors'
    ]
    
    for achievement in achievements1:
        p = doc.add_paragraph(achievement, style='List Bullet')
        p.runs[0].font.size = Pt(10)
    
    tech_stack1 = doc.add_paragraph()
    tech_stack1.add_run('Technologies: ').bold = True
    tech_stack1.add_run('React.js, Next.js, TypeScript, Laravel, Node.js, Docker, Kubernetes, AWS, GitLab CI/CD, Prometheus, Grafana, ELK Stack')
    tech_stack1.runs[1].font.size = Pt(9)
    tech_stack1.runs[1].font.italic = True
    
    doc.add_paragraph()
    
    # Expérience 2
    exp2_title = doc.add_paragraph()
    exp2_title.add_run('Développeur Full Stack Junior').bold = True
    exp2_title.runs[0].font.size = Pt(12)
    exp2_title.runs[0].font.color.rgb = RGBColor(30, 41, 59)
    
    exp2_company = doc.add_paragraph()
    exp2_company.add_run('Freelance / Projets Clients').bold = True
    exp2_company.runs[0].font.color.rgb = RGBColor(216, 44, 46)
    
    exp2_meta = doc.add_paragraph()
    exp2_meta.add_run('📅 Janvier 2019 - Août 2021 (2.5 ans) | 📍 Abidjan, Côte d\'Ivoire')
    exp2_meta.runs[0].font.size = Pt(9)
    exp2_meta.runs[0].font.color.rgb = RGBColor(100, 116, 139)
    
    achievements2 = [
        'Développement de 10+ sites web pour PME locales',
        'Création d\'APIs REST avec Laravel et Node.js',
        'Intégration de systèmes de paiement mobile (Orange Money, MTN Mobile Money)',
        'Déploiement et maintenance sur serveurs VPS (DigitalOcean, AWS)',
        'Satisfaction client de 95% avec suivi post-livraison'
    ]
    
    for achievement in achievements2:
        p = doc.add_paragraph(achievement, style='List Bullet')
        p.runs[0].font.size = Pt(10)
    
    tech_stack2 = doc.add_paragraph()
    tech_stack2.add_run('Technologies: ').bold = True
    tech_stack2.add_run('HTML5/CSS3, JavaScript, Bootstrap, Laravel, MySQL, WordPress, AWS EC2')
    tech_stack2.runs[1].font.size = Pt(9)
    tech_stack2.runs[1].font.italic = True
    
    doc.add_paragraph()
    
    # ========================================
    # FORMATION
    # ========================================
    
    section_heading = doc.add_heading('🎓 FORMATION', level=2)
    section_heading.runs[0].font.color.rgb = RGBColor(216, 44, 46)
    section_heading.runs[0].font.size = Pt(16)
    
    # Formation 1
    edu1_title = doc.add_paragraph()
    edu1_title.add_run('Licence en Réseaux et Systèmes').bold = True
    edu1_title.runs[0].font.size = Pt(11)
    
    edu1_school = doc.add_paragraph()
    edu1_school.add_run('IFRI (Institut de Formation et de Recherche Informatique)').bold = True
    edu1_school.runs[0].font.color.rgb = RGBColor(37, 99, 235)
    
    edu1_meta = doc.add_paragraph('📅 2017 - 2019 | 📍 Abidjan, Côte d\'Ivoire')
    edu1_meta.runs[0].font.size = Pt(9)
    edu1_meta.runs[0].font.color.rgb = RGBColor(100, 116, 139)
    
    # Formation 2
    edu2_title = doc.add_paragraph()
    edu2_title.add_run('BTS en Maintenance Réseau Informatique').bold = True
    edu2_title.runs[0].font.size = Pt(11)
    
    edu2_school = doc.add_paragraph()
    edu2_school.add_run('IFRI (Institut de Formation et de Recherche Informatique)').bold = True
    edu2_school.runs[0].font.color.rgb = RGBColor(37, 99, 235)
    
    edu2_meta = doc.add_paragraph('📅 2015 - 2017 | 📍 Abidjan, Côte d\'Ivoire')
    edu2_meta.runs[0].font.size = Pt(9)
    edu2_meta.runs[0].font.color.rgb = RGBColor(100, 116, 139)
    
    doc.add_paragraph()
    
    # ========================================
    # CERTIFICATIONS
    # ========================================
    
    section_heading = doc.add_heading('🏆 CERTIFICATIONS', level=2)
    section_heading.runs[0].font.color.rgb = RGBColor(216, 44, 46)
    section_heading.runs[0].font.size = Pt(16)
    
    certifications = [
        ('AWS Certified Solutions Architect – Associate', 'Amazon Web Services (AWS)', '2024'),
        ('Docker Certified Associate', 'Docker Inc.', '2023'),
        ('React Advanced Patterns', 'Frontend Masters', '2023'),
        ('DevOps Engineering', 'Udemy / Coursera', '2022'),
        ('Laravel Professional Development', 'Laracasts', '2021')
    ]
    
    for cert_name, cert_issuer, cert_year in certifications:
        cert_p = doc.add_paragraph()
        cert_p.add_run('✅ ' + cert_name).bold = True
        cert_p.runs[0].font.size = Pt(10)
        
        cert_details = doc.add_paragraph()
        cert_details.add_run(f'   {cert_issuer} | 📅 {cert_year}')
        cert_details.runs[0].font.size = Pt(9)
        cert_details.runs[0].font.color.rgb = RGBColor(100, 116, 139)
    
    doc.add_paragraph()
    
    # ========================================
    # PROJETS MARQUANTS
    # ========================================
    
    section_heading = doc.add_heading('🚀 PROJETS MARQUANTS', level=2)
    section_heading.runs[0].font.color.rgb = RGBColor(216, 44, 46)
    section_heading.runs[0].font.size = Pt(16)
    
    # Projet 1
    proj1_title = doc.add_paragraph()
    proj1_title.add_run('Plateforme E-Commerce Multi-Vendeurs').bold = True
    proj1_title.runs[0].font.size = Pt(11)
    
    proj1_tech = doc.add_paragraph()
    proj1_tech.add_run('Technologies: ').bold = True
    proj1_tech.add_run('React.js, Next.js, Laravel, MySQL, Redis, Docker, AWS')
    proj1_tech.runs[1].font.size = Pt(9)
    proj1_tech.runs[1].font.color.rgb = RGBColor(37, 99, 235)
    
    proj1_desc = doc.add_paragraph(
        'Plateforme e-commerce complète avec gestion multi-vendeurs, paiements mobile money, système de notifications en temps réel (WebSockets).'
    )
    proj1_desc.runs[0].font.size = Pt(10)
    
    proj1_results = doc.add_paragraph()
    proj1_results.add_run('Résultats:').bold = True
    
    results1 = [
        '10,000+ utilisateurs actifs en 6 mois',
        '500+ transactions/jour en moyenne',
        'Temps de réponse API < 100ms (95th percentile)',
        'Disponibilité 99.9% (SLA respecté)'
    ]
    
    for result in results1:
        p = doc.add_paragraph('✅ ' + result, style='List Bullet')
        p.runs[0].font.size = Pt(9)
    
    # Projet 2
    proj2_title = doc.add_paragraph()
    proj2_title.add_run('Dashboard Analytics en Temps Réel').bold = True
    proj2_title.runs[0].font.size = Pt(11)
    
    proj2_tech = doc.add_paragraph()
    proj2_tech.add_run('Technologies: ').bold = True
    proj2_tech.add_run('React.js, TypeScript, Node.js, WebSockets, MongoDB, Kubernetes')
    proj2_tech.runs[1].font.size = Pt(9)
    proj2_tech.runs[1].font.color.rgb = RGBColor(37, 99, 235)
    
    proj2_desc = doc.add_paragraph(
        'Dashboard temps réel pour suivi métriques business avec visualisations interactives (Chart.js, D3.js).'
    )
    proj2_desc.runs[0].font.size = Pt(10)
    
    proj2_results = doc.add_paragraph()
    proj2_results.add_run('Résultats:').bold = True
    
    results2 = [
        'Latence < 50ms pour données temps réel',
        'Capacité de traitement 100,000 événements/seconde',
        'Architecture scalable auto-scaling Kubernetes'
    ]
    
    for result in results2:
        p = doc.add_paragraph('✅ ' + result, style='List Bullet')
        p.runs[0].font.size = Pt(9)
    
    # Projet 3
    proj3_title = doc.add_paragraph()
    proj3_title.add_run('Infrastructure Cloud AWS Multi-Environnements').bold = True
    proj3_title.runs[0].font.size = Pt(11)
    
    proj3_tech = doc.add_paragraph()
    proj3_tech.add_run('Technologies: ').bold = True
    proj3_tech.add_run('AWS (EC2, S3, RDS, Lambda, CloudFront), Terraform, GitLab CI/CD')
    proj3_tech.runs[1].font.size = Pt(9)
    proj3_tech.runs[1].font.color.rgb = RGBColor(37, 99, 235)
    
    proj3_desc = doc.add_paragraph(
        'Infrastructure complète AWS avec environnements Dev/Staging/Production automatisés via Terraform.'
    )
    proj3_desc.runs[0].font.size = Pt(10)
    
    proj3_results = doc.add_paragraph()
    proj3_results.add_run('Résultats:').bold = True
    
    results3 = [
        '40% de réduction des coûts infrastructure via auto-scaling intelligent',
        'Déploiement automatisé en < 5 minutes via CI/CD',
        'Backup automatisé quotidien avec RTO < 1 heure'
    ]
    
    for result in results3:
        p = doc.add_paragraph('✅ ' + result, style='List Bullet')
        p.runs[0].font.size = Pt(9)
    
    doc.add_paragraph()
    
    # ========================================
    # COMPÉTENCES TECHNIQUES
    # ========================================
    
    section_heading = doc.add_heading('🛠️ COMPÉTENCES TECHNIQUES', level=2)
    section_heading.runs[0].font.color.rgb = RGBColor(216, 44, 46)
    section_heading.runs[0].font.size = Pt(16)
    
    skills_categories = [
        ('Front-End Development', [
            'React.js / Next.js / Vue.js ⭐⭐⭐⭐⭐',
            'JavaScript ES6+ / TypeScript ⭐⭐⭐⭐⭐',
            'Tailwind CSS / Bootstrap / Sass ⭐⭐⭐⭐⭐',
            'Redux / Context API / State Management ⭐⭐⭐⭐'
        ]),
        ('Back-End Development', [
            'Laravel / PHP ⭐⭐⭐⭐⭐',
            'Node.js / Express.js ⭐⭐⭐⭐⭐',
            'REST API / GraphQL / WebSockets ⭐⭐⭐⭐⭐',
            'JWT / OAuth 2.0 / Authentication ⭐⭐⭐⭐'
        ]),
        ('DevOps & Cloud', [
            'AWS (EC2, S3, RDS, Lambda, CloudFront) ⭐⭐⭐⭐⭐',
            'Docker / Kubernetes / Docker Compose ⭐⭐⭐⭐⭐',
            'GitLab CI/CD / GitHub Actions / Jenkins ⭐⭐⭐⭐⭐',
            'Prometheus / Grafana / ELK Stack ⭐⭐⭐⭐',
            'Terraform / Ansible / IaC ⭐⭐⭐⭐'
        ]),
        ('Databases', [
            'MySQL / PostgreSQL ⭐⭐⭐⭐⭐',
            'MongoDB / Redis ⭐⭐⭐⭐'
        ])
    ]
    
    for category, skills in skills_categories:
        cat_heading = doc.add_paragraph()
        cat_heading.add_run(category).bold = True
        cat_heading.runs[0].font.size = Pt(11)
        cat_heading.runs[0].font.color.rgb = RGBColor(30, 41, 59)
        
        for skill in skills:
            p = doc.add_paragraph('• ' + skill)
            p.runs[0].font.size = Pt(9)
    
    doc.add_paragraph()
    
    # ========================================
    # LANGUES
    # ========================================
    
    section_heading = doc.add_heading('🌐 LANGUES', level=2)
    section_heading.runs[0].font.color.rgb = RGBColor(216, 44, 46)
    section_heading.runs[0].font.size = Pt(16)
    
    lang1 = doc.add_paragraph()
    lang1.add_run('Français: ').bold = True
    lang1.add_run('Natif (Langue maternelle)')
    lang1.runs[0].font.size = Pt(10)
    lang1.runs[1].font.size = Pt(10)
    
    lang2 = doc.add_paragraph()
    lang2.add_run('Anglais: ').bold = True
    lang2.add_run('Professionnel (B2) - Lu, écrit, parlé')
    lang2.runs[0].font.size = Pt(10)
    lang2.runs[1].font.size = Pt(10)
    
    doc.add_paragraph()
    
    # ========================================
    # CENTRES D'INTÉRÊT
    # ========================================
    
    section_heading = doc.add_heading('🎯 CENTRES D\'INTÉRÊT', level=2)
    section_heading.runs[0].font.color.rgb = RGBColor(216, 44, 46)
    section_heading.runs[0].font.size = Pt(16)
    
    interests = [
        'Open Source Contribution: Contributeur actif sur GitHub',
        'Veille Technologique: Suivi des dernières tendances DevOps, Cloud, Web3',
        'Mentorat: Formation de développeurs juniors via bootcamps locaux',
        'Blog Technique: Rédaction d\'articles sur Medium/Dev.to',
        'Sports: Course à pied, Fitness'
    ]
    
    for interest in interests:
        p = doc.add_paragraph('• ' + interest)
        p.runs[0].font.size = Pt(9)
    
    doc.add_paragraph()
    
    # ========================================
    # FOOTER
    # ========================================
    
    doc.add_paragraph('_' * 100)
    
    footer = doc.add_paragraph()
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer.add_run('Références disponibles sur demande').bold = True
    footer.runs[0].font.size = Pt(9)
    
    date_str = datetime.now().strftime('%d %B %Y')
    footer2 = doc.add_paragraph(f'CV généré le {date_str} - Version 2.0 - 2026 Edition')
    footer2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer2.runs[0].font.size = Pt(8)
    footer2.runs[0].font.color.rgb = RGBColor(100, 116, 139)
    
    footer3 = doc.add_paragraph('Format: ATS-Optimized DOCX')
    footer3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer3.runs[0].font.size = Pt(8)
    footer3.runs[0].font.color.rgb = RGBColor(100, 116, 139)
    
    return doc

def main():
    """Fonction principale"""
    print("🚀 Génération du CV en cours...")
    print("-" * 50)
    
    # Créer le CV
    cv = create_cv()
    
    # Sauvegarder
    output_path = 'CV-Claver-Kouakou-2026.docx'
    cv.save(output_path)
    
    print(f"✅ CV généré avec succès: {output_path}")
    print("-" * 50)
    print("\n📋 Sections incluses:")
    print("   ✅ En-tête professionnel")
    print("   ✅ Profil professionnel")
    print("   ✅ Expérience (2 postes détaillés)")
    print("   ✅ Formation (2 diplômes)")
    print("   ✅ Certifications (5)")
    print("   ✅ Projets marquants (3)")
    print("   ✅ Compétences techniques (4 catégories)")
    print("   ✅ Langues (2)")
    print("   ✅ Centres d'intérêt")
    print("\n🎯 Format: ATS-Optimized DOCX")
    print("📄 Compatible: Microsoft Word, Google Docs, LibreOffice")
    print("\n✨ Le CV est prêt à être utilisé!")

if __name__ == '__main__':
    main()
