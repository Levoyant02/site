# Logo Fawass - Guide d'Utilisation

## 🎨 Logo dans la Navigation

Le logo Fawass est maintenant intégré dans la barre de navigation du site !

## 📁 Fichier Logo

### **Emplacement**
```
/static/images/logo.png
```

### **Spécifications Recommandées**
- **Format** : PNG (recommandé pour la transparence)
- **Dimensions** : 120x40px ou ratio 3:1
- **Taille** : Maximum 50KB
- **Fond** : Transparent de préférence
- **Couleurs** : Compatible avec le rouge Fawass (#e50914)

## 🎯 Intégration

### **HTML Structure**
```html
<div class="nav-logo">
    <a href="{% url 'index' %}">
        <img src="{% static 'images/logo.png' %}" alt="Fawass Logo" class="logo-img">
        <span class="logo-text">FAWASS</span>
    </a>
</div>
```

### **CSS Styles**
```css
.nav-logo a {
    display: flex;
    align-items: center;
    gap: 10px;
}

.logo-img {
    height: 40px;
    width: auto;
    object-fit: contain;
    transition: var(--transition);
}

.logo-img:hover {
    transform: scale(1.05);
}

.logo-text {
    font-size: 1.8rem;
    font-weight: 700;
}
```

## 📱 Responsive Design

### **Desktop**
- Logo : 40px de hauteur
- Texte : 1.8rem
- Espacement : 10px entre logo et texte

### **Mobile**
- Logo : 35px de hauteur
- Texte : 1.5rem
- Même espacement

## 🎨 Design Guidelines

### **Logo Idéal pour Fawass**
1. **Couleurs** : Rouge (#e50914), blanc, noir
2. **Style** : Moderne, professionnel
3. **Éléments** : Peut inclure des motifs togolais
4. **Lisibilité** : Clair sur fond blanc et foncé

### **Exemples de Contenu**
- Nom "FAWASS" stylisé
- Icône représentant le commerce/Togo
- Slogan court si espace suffisant
- Motifs géométriques africains

## 🔧 Personnalisation

### **Changer la Taille**
```css
.logo-img {
    height: 50px; /* Ajuster selon besoin */
}
```

### **Masquer le Texte (Logo seul)**
```css
.logo-text {
    display: none;
}
```

### **Logo Centré Mobile**
```css
@media (max-width: 768px) {
    .nav-logo {
        justify-content: center;
    }
}
```

## ✨ Effets Visuels

### **Hover Effect**
- Zoom léger (scale 1.05)
- Transition fluide
- Changement de couleur du texte

### **Animation d'Entrée**
```css
.logo-img {
    animation: fadeInLogo 0.5s ease-in;
}

@keyframes fadeInLogo {
    from { opacity: 0; transform: translateY(-10px); }
    to { opacity: 1; transform: translateY(0); }
}
```

## 🚀 Avantages

1. **Identité Visuelle** : Renforce la marque Fawass
2. **Professionnalisme** : Aspect plus corporate
3. **Navigation** : Retour à l'accueil intuitif
4. **Responsive** : S'adapte à tous les écrans
5. **Performance** : Optimisé pour le web

## 📋 Checklist

- ✅ Logo ajouté dans `/static/images/logo.png`
- ✅ HTML mis à jour avec balise `<img>`
- ✅ CSS stylé pour l'affichage
- ✅ Responsive design implémenté
- ✅ Effets hover ajoutés
- ✅ Alt text pour l'accessibilité

## 🎉 Résultat

Votre site Fawass a maintenant un **logo professionnel** dans la navigation qui :
- S'affiche parfaitement sur tous les appareils
- Améliore l'identité visuelle
- Facilite la navigation (clic = retour accueil)
- Renforce la crédibilité de l'entreprise

**Le logo est prêt à être utilisé !** 🚀
