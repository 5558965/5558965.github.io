// Script de vérification des animations dans la console du navigateur
// À copier-coller dans la console (F12) sur https://5558965-github-io.vercel.app/index-en.html

console.log('🔍 Vérification des animations de compétences...\n');

// 1. Vérifier que les éléments existent
const skillItems = document.querySelectorAll('.skill-item');
console.log(`✅ Nombre de compétences trouvées: ${skillItems.length}`);

if (skillItems.length === 0) {
    console.error('❌ ERREUR: Aucune compétence trouvée!');
} else {
    // 2. Vérifier les pourcentages actuels
    skillItems.forEach((item, index) => {
        const progressBar = item.querySelector('.progress-bar');
        const percentText = item.querySelector('.skill-percent');
        
        if (progressBar && percentText) {
            const width = progressBar.style.width;
            const text = percentText.textContent;
            const skillName = item.querySelector('.skill-name')?.textContent || 'Unknown';
            
            console.log(`${index + 1}. ${skillName}: ${width} (texte: ${text})`);
            
            // Vérifier si à 0%
            if (width === '0%' || width === '') {
                console.warn(`⚠️  ${skillName} est à 0% - Animation pas encore déclenchée`);
            }
        }
    });
    
    // 3. Vérifier si le script d'animation est présent
    const scripts = Array.from(document.querySelectorAll('script'));
    const hasAnimationScript = scripts.some(script => 
        script.textContent.includes('animateSkills') || 
        script.textContent.includes('skillsAnimated')
    );
    
    console.log(`\n📜 Script d'animation présent: ${hasAnimationScript ? '✅ OUI' : '❌ NON'}`);
    
    // 4. Afficher les logs du script d'animation
    console.log('\n📝 Cherchez dans les logs ci-dessus:');
    console.log('   - "🎬 Tentative d\'animation"');
    console.log('   - "📊 X compétences trouvées"');
    console.log('   - "✅ Animation déjà effectuée"');
}

// 5. Forcer l'animation manuellement (au cas où)
console.log('\n🔄 Pour forcer l\'animation manuellement, tapez:');
console.log('   window.scrollTo(0, document.querySelector("#skills").offsetTop - 100)');
