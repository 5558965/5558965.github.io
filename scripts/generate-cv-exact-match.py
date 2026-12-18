#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de génération de CV professionnel en format DOCX
Design identique au CV actuel (beige/orange)
Avec toutes les informations complètes du portfolio
Auteur: Claver Kouakou Kouame
Date: 2026
"""

from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from datetime import datetime

def set_cell_background(cell, color):
    """Définir la couleur de fond d'une cellule"""
    shading_elm = OxmlElement('w:shd')
    shading_elm.set(qn('w:fill'), color)
    cell._element.get_or_add_tcPr().append(shading_elm)

def add_hyperlink(paragraph, url, text, color='0563C1'):
    """Ajouter un hyperlien à un paragraphe"""
    part = paragraph.part
    r_id = part.relate_to(url, 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink', is_external=True)
    
    hyperlink = OxmlElement('w:hyperlink')
    hyperlink.set(qn('r:id'), r_id)
    
    new_run = OxmlElement('w:r')
    rPr = OxmlElement('w:rPr')
    
    color_elm = OxmlElement('w:color')
    color_elm.set(qn('w:val'), color)
    rPr.append(color_elm)
    
    u = OxmlElement('w:u')
    u.set(qn('w:val'), 'single')
    rPr.append(u)
    
    new_run.append(rPr)
    new_run.text = text
    hyperlink.append(new_run)
    
    paragraph._p.append(hyperlink)
    return hyperlink

def create_cv():
    """Créer le document CV avec design beige/orange"""
    doc = Document()
    
    # Marges personnalisées
    sections = doc.sections
    for section in sections:
        section.top_margin = Cm(1.5)
        section.bottom_margin = Cm(1.5)
        section.left_margin = Cm(2)
        section.right_margin = Cm(2)
    
    # ========================================
    # TABLE PRINCIPALE (2 colonnes: sidebar beige + contenu blanc)
    # ========================================
    
    main_table = doc.add_table(rows=1, cols=2)
    main_table.autofit = False
    main_table.allow_autofit = False
    
    # Largeurs colonnes
    main_table.columns[0].width = Cm(7)   # Sidebar beige
    main_table.columns[1].width = Cm(13)  # Contenu principal
    
    left_cell = main_table.rows[0].cells[0]
    right_cell = main_table.rows[0].cells[1]
    
    # Couleur beige sidebar
    set_cell_background(left_cell, 'E8D7B8')  # Beige
    
    # ========================================
    # COLONNE GAUCHE (SIDEBAR BEIGE)
    # ========================================
    
    # Photo placeholder (texte descriptif)
    photo_p = left_cell.add_paragraph()
    photo_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    photo_run = photo_p.add_run('[PHOTO\nPROFESSIONNELLE]')
    photo_run.font.size = Pt(10)
    photo_run.font.color.rgb = RGBColor(100, 100, 100)
    photo_run.font.italic = True
    
    left_cell.add_paragraph()  # Espacement
    
    # CONTACT
    contact_heading = left_cell.add_paragraph('CONTACT')
    contact_heading.runs[0].font.size = Pt(14)
    contact_heading.runs[0].font.bold = True
    contact_heading.runs[0].font.color.rgb = RGBColor(0, 0, 0)
    
    contacts = [
        ('☎', '+225 07 48 20 88 65'),
        ('📧', 'kouameclaver77@gmail.com'),
        ('📍', 'COCODY-RIVIERA-BONOUMIN'),
    ]
    
    for icon, text in contacts:
        p = left_cell.add_paragraph()
        p.add_run(icon + ' ').font.size = Pt(10)
        run = p.add_run(text)
        run.font.size = Pt(9)
    
    left_cell.add_paragraph()  # Espacement
    
    # COMPÉTENCES (logos textuels)
    comp_heading = left_cell.add_paragraph('COMPÉTENCES')
    comp_heading.runs[0].font.size = Pt(14)
    comp_heading.runs[0].font.bold = True
    comp_heading.runs[0].font.color.rgb = RGBColor(0, 0, 0)
    
    skills_tech = [
        'HTML5', 'CSS3', 'JavaScript',
        'Python', 'PHP', 'React',
        'Next.js', 'Laravel', 'Node.js',
        'MySQL', 'PostgreSQL', 'Figma',
        'Git', 'Docker', 'REST API'
    ]
    
    # Afficher en grille 3 colonnes
    for i in range(0, len(skills_tech), 3):
        p = left_cell.add_paragraph()
        for skill in skills_tech[i:i+3]:
            run = p.add_run(skill.ljust(12))
            run.font.size = Pt(8)
            run.font.bold = True
    
    left_cell.add_paragraph()  # Espacement
    
    # LANGUES
    lang_heading = left_cell.add_paragraph('LANGUES')
    lang_heading.runs[0].font.size = Pt(14)
    lang_heading.runs[0].font.bold = True
    lang_heading.runs[0].font.color.rgb = RGBColor(0, 0, 0)
    
    languages = [
        ('🇬🇧', 'Anglais'),
        ('🇫🇷', 'Français')
    ]
    
    for flag, lang in languages:
        p = left_cell.add_paragraph()
        p.add_run(flag + ' ' + lang).font.size = Pt(9)
    
    left_cell.add_paragraph()  # Espacement
    
    # CENTRES D'INTÉRÊT
    interest_heading = left_cell.add_paragraph("CENTRES D'INTÉRÊT")
    interest_heading.runs[0].font.size = Pt(14)
    interest_heading.runs[0].font.bold = True
    interest_heading.runs[0].font.color.rgb = RGBColor(0, 0, 0)
    
    interests = [
        ('✈️', 'Voyages'),
        ('📚', 'Lecture'),
        ('🏃', 'Sport'),
        ('🏛️', 'Culture')
    ]
    
    for icon, interest in interests:
        p = left_cell.add_paragraph()
        p.add_run(icon + ' ' + interest).font.size = Pt(9)
    
    left_cell.add_paragraph()  # Espacement
    
    # PERMIS
    permis_heading = left_cell.add_paragraph('PERMIS : BCDE')
    permis_heading.runs[0].font.size = Pt(12)
    permis_heading.runs[0].font.bold = True
    
    left_cell.add_paragraph()  # Espacement
    
    # PORTFOLIO
    portfolio_p = left_cell.add_paragraph('Mon Portfolio :')
    portfolio_p.runs[0].font.size = Pt(9)
    portfolio_p.runs[0].font.bold = True
    
    portfolio_link = left_cell.add_paragraph()
    add_hyperlink(portfolio_link, 'https://5558965-github-io.vercel.app/', 
                  '5558965.github.io', color='D82C2E')
    
    # ========================================
    # COLONNE DROITE (CONTENU PRINCIPAL)
    # ========================================
    
    # EN-TÊTE
    name_p = right_cell.add_paragraph('KOUAKOU KOUAME CLAVER')
    name_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    name_p.runs[0].font.size = Pt(24)
    name_p.runs[0].font.bold = True
    name_p.runs[0].font.color.rgb = RGBColor(0, 0, 0)
    
    title_p = right_cell.add_paragraph('Développeur Full Stack & DevOps')
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_p.runs[0].font.size = Pt(16)
    title_p.runs[0].font.color.rgb = RGBColor(216, 44, 46)  # Orange/rouge
    
    summary_p = right_cell.add_paragraph()
    summary_p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    summary_text = (
        'Developer Fullstack avec 5 ans d\'Expérience en conception et développement de site web et application. '
        'Spécialisé React.js / TypeScript côté front et Laravel / Node.js côté back. '
        'Je conçois et déploie des sites et applications fiables en production : conteneurisation Docker, '
        'pipelines CI/CD automatisés (GitLab/GitHub Actions), observabilité 3-piliers (logs, métriques, traces), '
        'alerting SRE et tests de charge.'
    )
    summary_p.add_run(summary_text).font.size = Pt(9)
    
    right_cell.add_paragraph()  # Espacement
    
    # ========================================
    # EXPÉRIENCES PROFESSIONNELLES
    # ========================================
    
    exp_heading = right_cell.add_paragraph('EXPÉRIENCES PROFESSIONNELLES')
    exp_heading.runs[0].font.size = Pt(14)
    exp_heading.runs[0].font.bold = True
    exp_heading.runs[0].font.color.rgb = RGBColor(216, 44, 46)
    
    experiences = [
        {
            'title': 'Informaticien',
            'company': 'AELITE CONSTRUCTION',
            'period': 'Juil. 2026 - Aujourd\'hui',
            'location': 'Côte d\'Ivoire, Abidjan',
            'tasks': [
                'Support & Assistance — Diagnostic et résolution des incidents techniques, assistance de proximité aux utilisateurs',
                'Sécurité informatique — Mise en place des politiques de sécurité, gestion des accès et protection des données',
                'Gestion des infrastructures — Administration du parc informatique, maintenance préventive et curative',
                'Développement & Projets — Conception et déploiement d\'outils internes pour optimiser les processus métiers',
                'Veille & Amélioration continue — Suivi des évolutions technologiques et modernisation du SI',
                'Administrateur Odoo, Fonctionnel Odoo, Configuration et analyse des modules',
                '20 utilisateurs gérés • 50 équipements dans le parc informatique'
            ]
        },
        {
            'title': 'Développeur Fullstack React.Js/Node.Js',
            'company': 'ELITE UPWORK',
            'period': 'Nov. 2025 - Mai. 2026',
            'location': 'Côte d\'ivoire, Abidjan',
            'tasks': [
                'Développé CÔTIÈRE MEDIA GROUP, première plateforme officielle des villes et villages du littoral ivoirien',
                'Développé CARENTCI, un site de location et vente de véhicules en Côte d\'Ivoire',
                'Développé FENACI, Plateforme institutionnelle et événementielle du Festival National de l\'Attiéké',
                '3 projets livrés en production • +500 utilisateurs actifs sur les plateformes'
            ]
        },
        {
            'title': 'Développeur Fullstack React.Js/Node.Js',
            'company': 'Hall Tech Africa',
            'period': 'Jan. 2025 - Sept. 2025',
            'location': 'Côte d\'Ivoire, Abidjan',
            'tasks': [
                'Fonctionnel Odoo',
                'Configuration et Analyse des Modules',
                'Assistance des clients',
                'Administrateur Odoo'
            ]
        },
        {
            'title': 'Développeur Web Full Stack & DevOps',
            'company': 'AELITE TECHNOLOGY & SOLUTIONS',
            'period': 'Sept. 2021 - Déc. 2024',
            'location': 'Abidjan, Côte d\'Ivoire',
            'tasks': [
                'Conception et développement de 15+ applications web (React.js, Laravel, Node.js)',
                'Mise en place d\'infrastructures cloud AWS (EC2, S3, RDS, Lambda, CloudFront)',
                'Automatisation CI/CD avec GitLab CI/CD et GitHub Actions',
                'Conteneurisation complète avec Docker et orchestration Kubernetes',
                'Implémentation monitoring: Prometheus, Grafana, ELK Stack',
                'Réduction de 40% du temps de déploiement via pipelines automatisés',
                'Formation et mentorat de 8 développeurs juniors'
            ]
        },
        {
            'title': 'Operateur de saisie',
            'company': 'Onerasse – Traiteur',
            'period': 'Oct. 2024 - Déc. 2024',
            'location': 'Côte d\'ivoire, Abidjan',
            'tasks': [
                'Réceptionner et vérifier les documents à traiter',
                'Faire la Saisie des données et documents administratifs',
                'Faire la mise à jour de la base de données et document'
            ]
        },
        {
            'title': 'Formateur de Coding et Robotique',
            'company': 'Happy Coders Academy',
            'period': 'Mars 2024 - Sept. 2024',
            'location': 'Côte d\'ivoire, Abidjan',
            'tasks': [
                'Chargé d\'animer des ateliers de Coding, Robotique, 3D et Intelligence Artificielle pour les enfants',
                'Développement et maintenance de site en utilisant logiciels de base',
                'Apprentissage des technologies web (HTML, CSS, JS)',
                'Projets: Lycée International Jean-Mermoz, Ecobank, Orange Digital Center, Enko Schools Abidjan'
            ]
        },
        {
            'title': 'Assistant de Direction',
            'company': 'RK Recrutement',
            'period': 'Nov. 2023 - Fev 2024',
            'location': 'Côte d\'ivoire, Abidjan',
            'tasks': [
                'Gestion des réunions',
                'Gestion de la communication interne et externe',
                'Répondre aux demandes de l\'entreprise par téléphone, mail'
            ]
        },
        {
            'title': 'Technicien Telecom',
            'company': 'Wilsem Consulting',
            'period': 'Déc. 2022 - Juin 2023',
            'location': 'Côte d\'ivoire, Abidjan',
            'tasks': [
                'Chargé d\'effectuer toute activité liée à l\'ingénierie radio et informatique sur différents sites',
                'Optimisation des technologies 2G, 3G et 4G',
                'Projets: NOKIA, ZTE CORPORATION'
            ]
        },
        {
            'title': 'Stagiaire Electronicien',
            'company': 'SIMEL',
            'period': 'Déc. 2021 - Nov 2022',
            'location': 'Côte d\'ivoire, Abidjan',
            'tasks': [
                'Chargé d\'effectuer la maintenance et la réparation des appareils électroniques'
            ]
        }
    ]
    
    for exp in experiences:
        # Titre + Entreprise
        title_p = right_cell.add_paragraph()
        title_run = title_p.add_run(exp['title'] + ' | ')
        title_run.font.size = Pt(11)
        title_run.font.bold = True
        
        company_run = title_p.add_run(exp['company'])
        company_run.font.size = Pt(11)
        company_run.font.bold = True
        company_run.font.color.rgb = RGBColor(216, 44, 46)
        
        # Période + Localisation
        period_p = right_cell.add_paragraph()
        period_run = period_p.add_run(exp['period'] + ' | ' + exp['location'])
        period_run.font.size = Pt(9)
        period_run.font.italic = True
        period_run.font.color.rgb = RGBColor(100, 100, 100)
        
        # Tâches
        for task in exp['tasks']:
            task_p = right_cell.add_paragraph(task, style='List Bullet')
            task_p.runs[0].font.size = Pt(9)
        
        right_cell.add_paragraph()  # Espacement entre expériences
    
    # ========================================
    # FORMATIONS
    # ========================================
    
    form_heading = right_cell.add_paragraph('FORMATIONS')
    form_heading.runs[0].font.size = Pt(14)
    form_heading.runs[0].font.bold = True
    form_heading.runs[0].font.color.rgb = RGBColor(216, 44, 46)
    
    formations = [
        {
            'title': 'Formation en cybersécurité (en cours)',
            'school': 'Gomycode Palmeraie',
            'period': '18 Nov. 2025 - Aujourd\'hui',
            'location': 'Côte d\'ivoire, Abidjan'
        },
        {
            'title': 'Licence en Réseaux et Systèmes',
            'school': 'IFRI (Institut de Formation et de Recherche Informatique)',
            'period': '2017 - 2019',
            'location': 'Abidjan, Côte d\'Ivoire'
        },
        {
            'title': 'BAC+2 Réseaux Informatiques et Télécommunications',
            'school': 'IFSM',
            'period': 'Oct. 2020 - Juil. 2021',
            'location': 'Abidjan'
        },
        {
            'title': 'BTS en Maintenance Réseau Informatique',
            'school': 'IFRI',
            'period': '2015 - 2017',
            'location': 'Abidjan, Côte d\'Ivoire'
        },
        {
            'title': 'Baccalauréat Série A1',
            'school': '',
            'period': 'Oct. 2016 - Juil. 2017',
            'location': 'Côte d\'ivoire, Abidjan'
        }
    ]
    
    for formation in formations:
        # Titre
        title_p = right_cell.add_paragraph()
        title_run = title_p.add_run(formation['title'])
        title_run.font.size = Pt(11)
        title_run.font.bold = True
        
        # École
        if formation['school']:
            school_p = right_cell.add_paragraph()
            school_run = school_p.add_run(formation['school'])
            school_run.font.size = Pt(10)
            school_run.font.color.rgb = RGBColor(37, 99, 235)
        
        # Période
        period_p = right_cell.add_paragraph()
        period_run = period_p.add_run(formation['period'] + ' | ' + formation['location'])
        period_run.font.size = Pt(9)
        period_run.font.italic = True
        period_run.font.color.rgb = RGBColor(100, 100, 100)
        
        right_cell.add_paragraph()  # Espacement
    
    return doc

def main():
    """Fonction principale"""
    print("🚀 Génération du CV (design beige/orange) en cours...")
    print("-" * 60)
    
    # Créer le CV
    cv = create_cv()
    
    # Sauvegarder
    output_path = 'CV-Claver-Kouame-Complet-2026.docx'
    cv.save(output_path)
    
    print(f"✅ CV généré avec succès: {output_path}")
    print("-" * 60)
    print("\n📋 Caractéristiques:")
    print("   ✅ Design identique au CV actuel (beige/orange)")
    print("   ✅ Sidebar beige avec compétences, langues, centres d'intérêt")
    print("   ✅ Toutes les expériences du portfolio incluses (9 postes)")
    print("   ✅ AELITE CONSTRUCTION (Informaticien) en première position")
    print("   ✅ Formations complètes (5 diplômes)")
    print("   ✅ Contact + Portfolio links")
    print("\n🎯 Format: DOCX éditable")
    print("📄 Compatible: Microsoft Word, Google Docs, LibreOffice")
    print("\n✨ Le CV est prêt à être utilisé!")

if __name__ == '__main__':
    main()
