# Images pour l'Application Django Fawass

## 🎯 Images du Carrousel Héro (OBLIGATOIRES)

### Structure des Images Héro
Placez ces 5 images dans le dossier `/static/images/hero/` :

#### **hero-slide-1.jpg** - Slide d'Accueil
- **Dimensions** : 1920x1080px (Full HD) ou ratio 16:9
- **Format** : JPG (recommandé)
- **Taille** : Maximum 800KB
- **Contenu suggéré** :
  - Vue générale de l'entreprise Fawass
  - Paysage togolais avec logo Fawass
  - Commerce local dynamique
  - Équipe Fawass au travail

#### **hero-slide-2.jpg** - Produits de Qualité
- **Dimensions** : 1920x1080px (Full HD) ou ratio 16:9
- **Format** : JPG (recommandé)
- **Taille** : Maximum 800KB
- **Contenu suggéré** :
  - Vitrine de produits variés et attractifs
  - Vêtements wax togolais de qualité
  - Produits soigneusement sélectionnés
  - Mise en scène professionnelle

#### **hero-slide-3.jpg** - Service Excellence
- **Dimensions** : 1920x1080px (Full HD) ou ratio 16:9
- **Format** : JPG (recommandé)
- **Taille** : Maximum 800KB
- **Contenu suggéré** :
  - Équipe Fawass en action (service client)
  - Interaction client-vendeur chaleureuse
  - Ambiance professionnelle togolaise
  - Service de qualité en action

#### **hero-slide-4.jpg** - Innovation Technologique
- **Dimensions** : 1920x1080px (Full HD) ou ratio 16:9
- **Format** : JPG (recommandé)
- **Taille** : Maximum 800KB
- **Contenu suggéré** :
  - Smartphones dernière génération
  - Accessoires high-tech modernes
  - Technologies digitales
  - Innovation et modernité

#### **hero-slide-5.jpg** - Tradition Togolaise
- **Dimensions** : 1920x1080px (Full HD) ou ratio 16:9
- **Format** : JPG (recommandé)
- **Taille** : Maximum 800KB
- **Contenu suggéré** :
  - Café togolais local de qualité
  - Produits artisanaux traditionnels
  - Vêtements traditionnels togolais
  - Patrimoine culturel du Togo

### Image de Fond (Background)
- **Nom du fichier** : `hero-background.jpg`
- **Dimensions recommandées** : 1920x1080px (Full HD)
- **Format** : JPG (recommandé pour les photos)
- **Taille** : Maximum 800KB pour des performances optimales
- **Contenu suggéré** : 
  - Texture subtile ou motif géométrique
  - Paysage togolais en arrière-plan
  - Ambiance chaleureuse et professionnelle
  - Couleurs neutres qui s'harmonisent avec le rouge Fawass

### Image À propos (Page À propos)
- **Nom du fichier** : `about-fawass.jpg`
- **Dimensions recommandées** : 600x400px ou ratio 3:2
- **Format** : JPG, PNG ou WebP
- **Taille** : Maximum 500KB pour des performances optimales
- **Contenu suggéré** : 
  - Photo du magasin/bureau Fawass
  - Équipe Fawass au travail
  - Produits Fawass bien disposés
  - Ambiance professionnelle togolaise
  - Couleurs harmonieuses avec le design

### Image de Fond du Body (Toute la page)
- **Nom du fichier** : `body-background.jpg`
- **Dimensions recommandées** : 1920x1080px (Full HD)
- **Format** : JPG (recommandé pour les photos)
- **Taille** : Maximum 1MB
- **Contenu suggéré** : 
  - Texture très subtile et discrète
  - Motifs géométriques légers
  - Couleurs neutres (beige, gris clair, blanc cassé)
  - Doit rester en arrière-plan sans gêner la lisibilité
  - Éviter les contrastes trop forts

### Image de Fond Secondaire (Sections)
- **Nom du fichier** : `section-background.jpg`
- **Dimensions recommandées** : 1920x1080px (Full HD)
- **Format** : JPG (recommandé pour les photos)
- **Taille** : Maximum 600KB
- **Contenu suggéré** : 
  - Texture plus subtile que l'image héro
  - Motifs africains discrets
  - Couleurs complémentaires au design

## 🖼️ Logo et Branding

### **logo.png** - Logo Principal
- **Emplacement** : `/static/images/logo.png`
- **Dimensions** : 200x80px ou ratio 5:2
- **Format** : PNG (avec transparence)
- **Taille** : Maximum 100KB
- **Contenu** : Logo officiel Fawass

## 📱 Images des Produits

### Images Uploadées via Admin
- **Emplacement** : `/media/products/` (géré automatiquement)
- **Formats supportés** : JPG, PNG, WebP
- **Taille recommandée** : 800x600px ou ratio 4:3
- **Taille maximum** : 2MB par image
- **Upload** : Via l'interface d'administration Django

### Instructions d'Upload
1. Accéder à l'admin Django : `/admin/`
2. Aller dans "Product images"
3. Cliquer sur "Add Product image"
4. Sélectionner le produit associé
5. Uploader l'image
6. Cocher "Is main" pour l'image principale

## 🔧 Instructions d'Installation des Images Héro

### Étapes d'Installation
1. **Créer le dossier** (s'il n'existe pas) :
   ```
   /static/images/hero/
   ```

2. **Placer les 5 images** avec ces noms EXACTEMENT :
   - `hero-slide-1.jpg`
   - `hero-slide-2.jpg`
   - `hero-slide-3.jpg`
   - `hero-slide-4.jpg`
   - `hero-slide-5.jpg`

3. **Redémarrer le serveur Django** :
   ```bash
   python manage.py runserver
   ```

### Fallback
Si une image manque, un placeholder coloré s'affichera automatiquement avec le texte du slide.

### Formats supportés
- JPG/JPEG (recommandé pour les photos)
- PNG (recommandé pour les logos/illustrations)
- WebP (recommandé pour les performances)

### Optimisation
Pour de meilleures performances, optimisez vos images avec des outils comme :
- TinyPNG (en ligne)
- ImageOptim (Mac)
- GIMP (gratuit, multiplateforme)
