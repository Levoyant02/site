# Images Multiples - Guide Complet

## ✨ Nouvelle Fonctionnalité : Images Multiples par Produit

Votre site Fawass supporte maintenant **plusieurs images par produit** avec une galerie interactive !

## 🎯 Fonctionnalités

### 📸 **Galerie d'Images**
- **Image principale** : Affichée en grand
- **Miniatures** : Galerie de vignettes cliquables
- **Navigation** : Clic sur les miniatures pour changer l'image principale
- **Zoom** : Clic sur l'image principale pour zoomer
- **Responsive** : S'adapte parfaitement aux mobiles

### 🏷️ **Gestion des Images**
- **Image principale** : Une seule par produit (marquée automatiquement)
- **Ordre d'affichage** : Contrôle de l'ordre des images
- **Texte alternatif** : Pour l'accessibilité
- **Compatibilité** : Fonctionne avec l'ancien système d'image unique

## 📁 Structure des Fichiers

### **Smartphone Samsung Galaxy**
```
media/products/
├── smartphone-samsung-galaxy-1.jpg (Principale - Vue de face)
├── smartphone-samsung-galaxy-2.jpg (Vue de dos)
└── smartphone-samsung-galaxy-3.jpg (Vue de profil)
```

### **Chemise Wax Africaine**
```
media/products/
├── chemise-wax-africaine-1.jpg (Principale - Vue complète)
├── chemise-wax-africaine-2.jpg (Détail des motifs)
└── chemise-wax-africaine-3.jpg (Vue portée)
```

### **Café Togolais Premium**
```
media/products/
├── cafe-togolais-premium-1.jpg (Principale - Sachet 500g)
├── cafe-togolais-premium-2.jpg (Grains de café)
└── cafe-togolais-premium-3.jpg (Plantation)
```

## 🛠️ Commandes Django

### **Ajouter les images multiples**
```bash
python manage.py add_product_images
```

### **Voir les produits avec images**
```bash
python manage.py shell
>>> from fawass_app.models import Product
>>> for p in Product.objects.all():
...     print(f"{p.name}: {p.images.count()} images")
```

## 📋 Spécifications Techniques

### **Format des Images**
- **Dimensions recommandées** : 800x800px (carré)
- **Formats supportés** : JPG, PNG, WebP
- **Taille maximale** : 500KB par image
- **Qualité** : Haute résolution pour le zoom

### **Nomenclature**
```
[nom-produit]-[numero].jpg

Exemples :
- smartphone-samsung-galaxy-1.jpg
- chemise-wax-africaine-1.jpg
- cafe-togolais-premium-1.jpg
```

## 🎨 Interface Utilisateur

### **Page de Détail Produit**
- **Image principale** : Grande image avec effet zoom
- **Galerie miniatures** : En dessous de l'image principale
- **Navigation** : Clic sur miniature = changement d'image
- **Indicateur actif** : Bordure rouge sur la miniature active

### **Pages Produits & Accueil**
- **Image affichée** : Image principale automatiquement
- **Fallback intelligent** : Si pas d'image multiple, utilise l'ancienne image
- **Placeholder** : Emoji si aucune image

## 🔧 Administration

### **Ajouter des Images via Admin Django**
1. Aller dans **Admin** > **Images de produits**
2. Cliquer **Ajouter une image de produit**
3. Sélectionner le **produit**
4. Uploader l'**image**
5. Définir le **texte alternatif**
6. Cocher **Image principale** si c'est l'image principale
7. Définir l'**ordre** (1, 2, 3...)

### **Règles Automatiques**
- ✅ **Une seule image principale** par produit (gérée automatiquement)
- ✅ **Ordre d'affichage** : Principale d'abord, puis par ordre croissant
- ✅ **Compatibilité** : Fonctionne avec les anciens produits

## 🚀 Avantages

### **Pour les Clients**
- **Meilleure visualisation** des produits
- **Détails multiples** : Face, dos, profil, détails
- **Expérience interactive** avec la galerie
- **Zoom** pour voir les détails

### **Pour Fawass**
- **Présentation professionnelle** des produits
- **Augmentation des ventes** grâce aux visuels
- **Flexibilité** : Autant d'images que nécessaire
- **SEO amélioré** avec les textes alternatifs

## 📱 Responsive Design

### **Desktop**
- Galerie horizontale sous l'image principale
- Miniatures 80x80px
- Hover effects sur les miniatures

### **Mobile**
- Galerie adaptée à l'écran
- Miniatures plus petites
- Navigation tactile optimisée

## 🎉 Résultat

Vos produits Fawass ont maintenant une **galerie d'images professionnelle** qui améliore l'expérience client et augmente les chances de conversion !

---

**Prêt à utiliser !** 🚀 Ajoutez vos images et testez la galerie interactive.
