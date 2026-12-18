#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script simple pour ajouter le script d'animation manquant dans index-en.html
"""

print("🔧 Ajout du script d'animation dans index-en.html...")

# Le script complet d'animation
animation_script = """<script>
    // Animation des compétences - VERSION ULTRA ROBUSTE avec multiple déclencheurs
    (function() {
        'use strict';
        
        let skillsAnimated = false;
        let animationAttempts = 0;
        const MAX_ATTEMPTS = 3;
        
        // Fonction d'animation des compétences
        function animateSkills() {
            if (skillsAnimated) {
                console.log('✅ Animation déjà effectuée');
                return;
            }
            
            animationAttempts++;
            console.log(`🎬 Tentative d'animation #${animationAttempts}`);
            
            const skillItems = document.querySelectorAll('.skill-item');
            console.log(`📊 ${skillItems.length} compétences trouvées`);
            
            if (skillItems.length === 0) {
                console.error('❌ Aucune compétence trouvée!');
                if (animationAttempts < MAX_ATTEMPTS) {
                    setTimeout(animateSkills, 500);
                }
                return;
            }
            
            skillsAnimated = true;
            
            skillItems.forEach((item, index) => {
                const percentElement = item.querySelector('.skill-percent');
                const progressBar = item.querySelector('.progress-bar');
                
                if (!percentElement || !progressBar) {
                    console.warn(`⚠️ Éléments manquants pour compétence #${index}`);
                    return;
                }
                
                const target = parseInt(percentElement.getAttribute('data-target')) || 0;
                console.log(`🎯 Compétence #${index}: ${target}%`);
                
                // Délai progressif pour effet cascade
                setTimeout(() => {
                    let current = 0;
                    const increment = target / 50;
                    
                    const timer = setInterval(() => {
                        current += increment;
                        if (current >= target) {
                            current = target;
                            clearInterval(timer);
                        }
                        
                        percentElement.textContent = Math.round(current) + '%';
                        progressBar.style.width = current + '%';
                        progressBar.setAttribute('aria-valuenow', Math.round(current));
                    }, 20);
                }, index * 150); // Délai de 150ms entre chaque barre
            });
            
            console.log('✅ Animation des compétences lancée!');
        }
        
        // Méthode 1: IntersectionObserver (préféré)
        function setupIntersectionObserver() {
            const skillsSection = document.getElementById('skills');
            
            if (!skillsSection) {
                console.warn('⚠️ Section #skills introuvable pour IntersectionObserver');
                return false;
            }
            
            const observer = new IntersectionObserver((entries) => {
                entries.forEach(entry => {
                    if (entry.isIntersecting && !skillsAnimated) {
                        console.log('👁️ IntersectionObserver: Section skills visible');
                        animateSkills();
                    }
                });
            }, { 
                threshold: 0.1,  // Très bas pour déclencher tôt
                rootMargin: '50px' // Commence 50px avant d'être visible
            });
            
            observer.observe(skillsSection);
            console.log('✅ IntersectionObserver configuré');
            return true;
        }
        
        // Méthode 2: Scroll listener (fallback)
        function setupScrollListener() {
            let scrollTimeout;
            
            window.addEventListener('scroll', function() {
                if (skillsAnimated) return;
                
                clearTimeout(scrollTimeout);
                scrollTimeout = setTimeout(() => {
                    const skillsSection = document.getElementById('skills');
                    if (!skillsSection) return;
                    
                    const rect = skillsSection.getBoundingClientRect();
                    const isVisible = rect.top < window.innerHeight && rect.bottom > 0;
                    
                    if (isVisible) {
                        console.log('📜 Scroll listener: Section skills visible');
                        animateSkills();
                    }
                }, 100);
            }, { passive: true });
            
            console.log('✅ Scroll listener configuré');
        }
        
        // Méthode 3: Timer automatique (dernier recours)
        function setupAutoTimer() {
            setTimeout(() => {
                if (!skillsAnimated) {
                    console.log('⏰ Timer automatique: Déclenchement forcé après 3 secondes');
                    animateSkills();
                }
            }, 3000);
            
            console.log('✅ Timer automatique configuré (3s)');
        }
        
        // Initialisation au chargement du DOM
        document.addEventListener('DOMContentLoaded', function() {
            console.log('🚀 Initialisation des animations de compétences');
            
            // Essayer les 3 méthodes
            const observerWorking = setupIntersectionObserver();
            setupScrollListener();
            setupAutoTimer();
            
            // Déclenchement immédiat si la section est déjà visible
            setTimeout(() => {
                const skillsSection = document.getElementById('skills');
                if (skillsSection) {
                    const rect = skillsSection.getBoundingClientRect();
                    const isVisible = rect.top < window.innerHeight && rect.bottom > 0;
                    
                    if (isVisible && !skillsAnimated) {
                        console.log('👀 Section déjà visible au chargement');
                        animateSkills();
                    }
                }
            }, 500);
        });
        
        // Déclenchement forcé si tout échoue (après 5 secondes)
        setTimeout(() => {
            if (!skillsAnimated) {
                console.warn('⚠️ FALLBACK FINAL: Animation forcée après 5 secondes');
                animateSkills();
            }
        }, 5000);
        
    })();
</script>"""

# Lire le fichier EN
with open('index-en.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Chercher où est tronqué (document.get)
truncated_pos = content.find('document.get')

if truncated_pos == -1:
    print("✅ Fichier n'est pas tronqué à 'document.get'")
    truncated_pos = content.find('observer.observe(document.get')
    
if truncated_pos != -1:
    print(f"⚠️  Troncature détectée à la position {truncated_pos}")
    # Prendre tout avant la troncature
    content = content[:truncated_pos]
    
# Ajouter le script complet + fermeture
content += animation_script + "\n    </section>\n"

# Chercher s'il y a du contenu après (sections suivantes)
# On va juste ajouter une fermeture minimale pour tester
content += """
<style>
    /* Styles additionnels si nécessaire */
</style>

</body>
</html>
"""

# Sauvegarder
with open('index-en-fixed.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("✅ Fichier index-en-fixed.html créé!")
print(f"📊 Taille: {len(content)} caractères")
print("\n⚠️  IMPORTANT: Vérifiez le fichier avant de remplacer index-en.html")
