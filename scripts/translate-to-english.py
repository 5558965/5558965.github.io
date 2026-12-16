#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de traduction automatique FR → EN pour index-en.html
Garde le code JavaScript et CSS intact
"""

import re

print("🌍 Traduction de index-en.html en anglais...")

# Dictionnaire de traductions FR → EN
translations = {
    # Navigation
    "Moi": "About",
    "Compétences": "Skills",
    "Expériences": "Experience",
    "Formation": "Education",
    "Certification": "Certification",
    "Portfolio": "Portfolio",
    "Projets": "Projects",
    "Recommandations": "Testimonials",
    "Contactez-nous": "Contact",
    
    # Hero Section
    "Développeur Full Stack & DevOps": "Full Stack & DevOps Developer",
    "Développeur Web Full Stack & DevOps / Cloud Engineer": "Full Stack Web Developer & DevOps / Cloud Engineer",
    "Developer Fullstack avec 5 ans d'Expérience": "Fullstack Developer with 5 years of Experience",
    "en conception et développement de site web et application": "in website and application design and development",
    "Spécialisé React.js / TypeScript côté front et Laravel / Node.js côté back": "Specialized in React.js / TypeScript on the frontend and Laravel / Node.js on the backend",
    "Je conçois et déploie des sites et applications fiables en production": "I design and deploy reliable websites and applications in production",
    "conteneurisation Docker": "Docker containerization",
    "pipelines CI/CD automatisés": "automated CI/CD pipelines",
    "observabilité 3-piliers": "3-pillar observability",
    "logs, métriques, traces": "logs, metrics, traces",
    "alerting SRE et tests de charge": "SRE alerting and load testing",
    
    # Boutons
    "Engagez-moi": "Hire Me",
    "Télécharger CV": "Download Resume",
    "Contactez-moi": "Contact Me",
    "Voir le projet": "View Project",
    "Voir le certificat": "View Certificate",
    
    # Stats
    "ans d'expérience": "Years of Experience",
    "Années d'expérience": "Years of Experience",
    "Postes occupés": "Positions Held",
    "Projets livrés": "Projects Delivered",
    "Certifications": "Certifications",
    
    # Badge
    "Disponible pour de nouveaux projets": "Available for New Projects",
    "Disponible à la location": "Available for Hire",
    "Disponible pour nouvelles missions": "Available for New Projects",
    "Disponible pour mission": "Available for Hire",
    
    # Skills Section
    "Mes compétences": "My Skills",
    "Technologies que je maîtrise": "Technologies I Master",
    
    # Experience Section
    "Expérience professionnelle": "Professional Experience",
    "Mes expériences professionnelles": "My Professional Experience",
    
    # Jobs
    "Informaticien": "IT Specialist",
    "Développeur Fullstack React.Js/Node.Js": "Fullstack Developer React.js/Node.js",
    "Développeur Web Full Stack & DevOps": "Full Stack Web Developer & DevOps",
    "Operateur de saisie": "Data Entry Operator",
    "Formateur de Coding et Robotique": "Coding and Robotics Instructor",
    "Assistant de Direction": "Executive Assistant",
    "Technicien Telecom": "Telecom Technician",
    "Stagiaire Electronicien": "Electronics Intern",
    
    # Months
    "Juil.": "Jul.",
    "Janvier": "January",
    "Février": "February",
    "Mars": "March",
    "Avril": "April",
    "Mai": "May",
    "Juin": "June",
    "Juillet": "July",
    "Août": "August",
    "Septembre": "September",
    "Octobre": "October",
    "Novembre": "November",
    "Décembre": "December",
    "Janv.": "Jan.",
    "Fev": "Feb",
    "Avr.": "Apr.",
    "Sept.": "Sep.",
    "Oct.": "Oct.",
    "Nov.": "Nov.",
    "Déc.": "Dec.",
    
    # Locations
    "Côte d'Ivoire": "Ivory Coast",
    "Côte d'ivoire": "Ivory Coast",
    "Abidjan": "Abidjan",
    
    # Time
    "Aujourd'hui": "Present",
    "aujourd'hui": "Present",
    
    # Tasks/Descriptions
    "Support & Assistance": "Support & Assistance",
    "Diagnostic et résolution des incidents techniques": "Diagnosis and resolution of technical incidents",
    "assistance de proximité aux utilisateurs": "on-site assistance to users",
    "Sécurité informatique": "IT Security",
    "Mise en place des politiques de sécurité": "Implementation of security policies",
    "gestion des accès et protection des données": "access management and data protection",
    "Gestion des infrastructures": "Infrastructure Management",
    "Administration du parc informatique": "IT infrastructure administration",
    "maintenance préventive et curative": "preventive and corrective maintenance",
    "Développement & Projets": "Development & Projects",
    "Conception et déploiement d'outils internes": "Design and deployment of internal tools",
    "pour optimiser les processus métiers": "to optimize business processes",
    "Veille & Amélioration continue": "Monitoring & Continuous Improvement",
    "Suivi des évolutions technologiques": "Tracking technological developments",
    "modernisation du SI": "IT system modernization",
    "Administrateur Odoo": "Odoo Administrator",
    "Fonctionnel Odoo": "Odoo Functional",
    "Configuration et analyse des modules": "Module configuration and analysis",
    "utilisateurs gérés": "users managed",
    "équipements dans le parc informatique": "equipment in IT infrastructure",
    
    # Projects
    "première plateforme officielle des villes et villages du littoral ivoirien": "first official platform for Ivorian coastal towns and villages",
    "un site de location et vente de véhicules": "a vehicle rental and sales website",
    "Plateforme institutionnelle et événementielle": "Institutional and event platform",
    "du Festival National de l'Attiéké": "of the National Attiéké Festival",
    "projets livrés en production": "projects delivered in production",
    "utilisateurs actifs sur les plateformes": "active users on platforms",
    
    # Long descriptions
    "Conception et développement de 15+ applications web": "Design and development of 15+ web applications",
    "Mise en place d'infrastructures cloud AWS": "Implementation of AWS cloud infrastructure",
    "Automatisation CI/CD avec GitLab CI/CD et GitHub Actions": "CI/CD automation with GitLab CI/CD and GitHub Actions",
    "Conteneurisation complète avec Docker et orchestration Kubernetes": "Complete containerization with Docker and Kubernetes orchestration",
    "Implémentation monitoring": "Implementation of monitoring",
    "Réduction de 40% du temps de déploiement via pipelines automatisés": "40% reduction in deployment time via automated pipelines",
    "Amélioration de 60% de la performance des applications via optimisation cloud": "60% improvement in application performance via cloud optimization",
    "Formation et mentorat de 8 développeurs juniors": "Training and mentoring of 8 junior developers",
    
    # Form labels
    "Réceptionner et vérifier les documents à traiter": "Receive and verify documents to be processed",
    "Faire la Saisie des données et documents administratifs": "Enter data and administrative documents",
    "Faire la mise à jour de la base de données et document": "Update the database and documents",
    "Chargé d'animer des ateliers de Coding, Robotique, 3D et Intelligence Artificielle pour les enfants": "Responsible for leading Coding, Robotics, 3D and Artificial Intelligence workshops for children",
    "Développement et maintenance de site en utilisant logiciels de base": "Website development and maintenance using basic software",
    "Apprentissage des technologies web": "Learning web technologies",
    "Développement frontend en HTML, CSS et JS": "Frontend development in HTML, CSS and JS",
    "Gestion des réunions": "Meeting management",
    "Gestion de la communication interne et externe": "Internal and external communication management",
    "Répondre aux demandes de l'entreprise par téléphone, mail": "Respond to company requests by phone, email",
    "Chargé d'effectuer toute activité liée à l'ingénierie radio et informatique sur différents sites": "Responsible for carrying out all activities related to radio and IT engineering on different sites",
    "Optimisation des technologies 2G, 3G et 4G": "Optimization of 2G, 3G and 4G technologies",
    "Chargé d'effectuer la maintenance et la réparation des appareils électroniques": "Responsible for the maintenance and repair of electronic devices",
    
    # Education
    "Formation en cybersécurité": "Cybersecurity Training",
    "en cours": "in progress",
    "Licence en Réseaux et Systèmes": "Bachelor's Degree in Networks and Systems",
    "BTS en Maintenance Réseau Informatique": "BTS in Computer Network Maintenance",
    "BAC+2 Réseaux Informatiques et Télécommunications": "2-Year Degree in Computer Networks and Telecommunications",
    "Baccalauréat Série A1": "High School Diploma Series A1",
    "Education de trois mois en modélisation de données by IYF et Mind Bank": "Three-month education in data modeling by IYF and Mind Bank",
    
    # Footer & misc
    "Tous droits réservés": "All rights reserved",
    "Développé avec": "Developed with",
    "par": "by",
    
    # Contact
    "Envoyez-moi un message": "Send me a message",
    "Votre nom": "Your name",
    "Votre email": "Your email",
    "Votre message": "Your message",
    "Envoyer": "Send",
}

# Lire le fichier
with open('index-en.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Compteur de traductions
translation_count = 0

# Appliquer les traductions
for fr, en in translations.items():
    # Échapper les caractères spéciaux pour regex
    fr_escaped = re.escape(fr)
    # Compter les occurrences avant remplacement
    count = len(re.findall(fr_escaped, content))
    if count > 0:
        content = re.sub(fr_escaped, en, content)
        translation_count += count
        print(f"  ✓ '{fr}' → '{en}' ({count}x)")

# Traductions spécifiques pour les attributs HTML
content = content.replace('lang="fr"', 'lang="en"')
content = content.replace('og:locale" content="fr_FR"', 'og:locale" content="en_US"')

# Sauvegarder
with open('index-en.html', 'w', encoding='utf-8') as f:
    f.write(content)

print(f"\n✅ Traduction terminée!")
print(f"📊 {translation_count} traductions appliquées")
print(f"📄 Fichier: index-en.html")
print(f"🌐 Langue: EN (English)")
