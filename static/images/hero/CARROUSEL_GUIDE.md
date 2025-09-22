# 🎠 Carrousel Héro - Guide Complet

## ✨ Carrousel d'Images Automatique Créé !

Votre page d'accueil Fawass dispose maintenant d'un **carrousel d'images automatique** avec défilement infini dans la section héro !

## 🎯 Fonctionnalités

### 📸 **5 Slides Dynamiques**
1. **Slide 1** : "Bienvenue chez Fawass" - Présentation générale
2. **Slide 2** : "Produits de Qualité" - Focus sur les produits
3. **Slide 3** : "Service Excellence" - Mise en avant du service
4. **Slide 4** : "Innovation Technologique" - Focus smartphones et tech
5. **Slide 5** : "Tradition Togolaise" - Café local et artisanat

### 🔄 **Défilement Automatique**
- **Durée** : 5 secondes par slide
- **Infini** : Retour au premier slide après le dernier
- **Pause** : Au survol de la souris (desktop)
- **Animation** : Effet Ken Burns (zoom + mouvement)

### 🎮 **Contrôles Interactifs**
- **Flèches** : Navigation manuelle (← →)
- **Indicateurs** : Points cliquables en bas
- **Tactile** : Swipe gauche/droite sur mobile
- **Responsive** : Adapté à tous les écrans

## 📁 Images Requises

Placez ces 5 images dans le dossier `/static/images/hero/` :

### **hero-slide-1.jpg**
- **Contenu** : Image d'accueil générale
- **Suggestions** : 
  - Paysage togolais
  - Commerce local
  - Équipe Fawass
  - Vue d'ensemble entreprise

### **hero-slide-2.jpg**
- **Contenu** : Focus produits qualité
- **Suggestions** :
  - Vitrine de produits variés
  - Vêtements wax
  - Produits de qualité
  - Sélection soignée

### **hero-slide-3.jpg**
- **Contenu** : Service client
- **Suggestions** :
  - Équipe souriante
  - Service client
  - Livraison
  - Satisfaction client

### **hero-slide-4.jpg**
- **Contenu** : Innovation technologique
- **Suggestions** :
  - Smartphones dernière génération
  - Accessoires high-tech
  - Technologies modernes
  - Digital et innovation

### **hero-slide-5.jpg**
- **Contenu** : Tradition togolaise
- **Suggestions** :
  - Café togolais
  - Produits artisanaux
  - Culture locale
  - Tradition et modernité

## 🎨 Spécifications Techniques

### **Format des Images**
- **Dimensions** : 1920x1080px (16:9) recommandé
- **Format** : JPG ou PNG
- **Taille** : Maximum 500KB par image
- **Qualité** : Haute résolution pour l'effet Ken Burns

### **Composition**
- **Zone de texte** : Laissez de l'espace à gauche pour le contenu
- **Contraste** : Images avec overlay orange/rouge
- **Lisibilité** : Évitez les zones trop chargées à gauche

## 🎛️ Personnalisation

### **Modifier la Durée**
```javascript
// Dans le JavaScript (ligne 204)
autoSlideInterval = setInterval(nextSlide, 5000); // 5000ms = 5 secondes
```

### **Ajouter des Slides**
1. Dupliquer un bloc `<div class="carousel-slide">` dans le HTML
2. Ajouter un indicateur `<button class="indicator" data-slide="X"></button>`
3. Créer l'image correspondante
4. Le JavaScript s'adapte automatiquement au nombre de slides

### **Modifier les Textes**
Éditez directement dans le template `index.html` :
- `hero-title` : Titre principal
- `hero-subtitle` : Sous-titre
- `hero-description` : Description
- `hero-buttons` : Boutons d'action

## 🎨 Styles CSS

### **Animation Ken Burns**
```css
@keyframes kenBurns {
    0% { transform: scale(1.1) translateX(0); }
    100% { transform: scale(1.2) translateX(-20px); }
}
```

### **Overlay Coloré**
```css
.slide-overlay {
    background: linear-gradient(135deg, 
        rgba(255, 89, 0, 0.7) 0%, 
        rgba(255, 107, 122, 0.6) 100%);
}
```

## 📱 Responsive Design

### **Desktop (> 768px)**
- Hauteur : 100vh (plein écran)
- Contrôles : 50px, côtés
- Indicateurs : 12px

### **Mobile (≤ 480px)**
- Hauteur : 70vh
- Contrôles : 40px, rapprochés
- Indicateurs : 10px
- Support swipe tactile

## 🚀 Fonctionnalités Avancées

### **Pause au Survol**
```javascript
heroCarousel.addEventListener('mouseenter', stopAutoSlide);
heroCarousel.addEventListener('mouseleave', startAutoSlide);
```

### **Navigation Tactile**
```javascript
// Swipe gauche = slide suivant
// Swipe droite = slide précédent
// Seuil : 50px minimum
```

### **Indicateurs Interactifs**
```javascript
indicators.forEach((indicator, index) => {
    indicator.addEventListener('click', () => {
        showSlide(index);
        restartAutoSlide();
    });
});
```

## 🎯 Messages par Slide

### **Slide 1 - Accueil**
- **Focus** : Bienvenue et présentation générale
- **CTA** : "Découvrir nos produits" + "En savoir plus"

### **Slide 2 - Produits**
- **Focus** : Qualité et variété des produits
- **CTA** : "Voir nos produits" + "Nous contacter"

### **Slide 3 - Service**
- **Focus** : Excellence du service client
- **CTA** : "Nous contacter" + "Notre équipe"

### **Slide 4 - Innovation**
- **Focus** : Technologies et smartphones
- **CTA** : "Voir smartphones" + "Tous les produits"

### **Slide 5 - Tradition**
- **Focus** : Café togolais et artisanat local
- **CTA** : "Café togolais" + "Notre histoire"

## ✅ Checklist de Mise en Place

- ✅ **HTML** : Structure carrousel créée
- ✅ **CSS** : Styles et animations ajoutés
- ✅ **JavaScript** : Logique automatique implémentée
- ✅ **Responsive** : Adapté mobile/desktop
- ✅ **Contrôles** : Flèches, indicateurs, tactile
- ⏳ **Images** : À ajouter dans `/static/images/hero/`

## 🎉 Résultat

Votre page d'accueil Fawass dispose maintenant d'un **carrousel professionnel** qui :

- ✨ **Captive** l'attention des visiteurs
- 🔄 **Défile automatiquement** toutes les 5 secondes
- 📱 **S'adapte** parfaitement aux mobiles
- 🎮 **Permet l'interaction** utilisateur
- 🎨 **Affiche** 5 messages clés de Fawass
- 🎯 **Couvre** tous les aspects de votre entreprise

**Ajoutez vos 5 images et profitez du carrousel automatique étendu !** 🚀

---

**Note sur les erreurs de lint** : Les erreurs CSS dans le HTML sont normales (styles inline) et n'affectent pas le fonctionnement.
