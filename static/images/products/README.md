# Images Produits - Application Django Fawass

## 🎯 Gestion des Images Produits

### Système d'Upload Django
L'application Django Fawass utilise un système d'upload d'images via l'interface d'administration. Les images ne sont plus stockées dans `/static/images/products/` mais dans `/media/products/`.

## 📁 Structure des Images

### Images Uploadées (Recommandé)
- **Emplacement** : `/media/products/` (géré automatiquement par Django)
- **Upload via** : Interface d'administration Django (`/admin/`)
- **Formats supportés** : JPG, PNG, WebP
- **Dimensions recommandées** : 800x600px ou ratio 4:3
- **Taille maximum** : 2MB par image

### Images Statiques (Optionnel)
- **Emplacement** : `/static/images/products/` (pour images par défaut)
- **Usage** : Images de démonstration ou placeholders
- **Formats** : JPG, PNG, WebP
- **Dimensions** : 400x400px (carré)

## 🔧 Instructions d'Upload via Admin

### Étapes pour Ajouter des Images
1. **Accéder à l'administration** :
   ```
   http://127.0.0.1:8000/admin/
   ```

2. **Créer un produit** :
   - Aller dans "Products" → "Add Product"
   - Remplir les informations du produit
   - Sauvegarder

3. **Ajouter des images au produit** :
   - Aller dans "Product images" → "Add Product image"
   - Sélectionner le produit créé
   - Uploader l'image
   - Cocher "Is main" pour l'image principale
   - Sauvegarder

4. **Ajouter plusieurs images** :
   - Répéter l'étape 3 pour chaque image
   - Une seule image doit être marquée "Is main"

## 📱 Exemples de Produits

### Produits de Démonstration
Si vous voulez ajouter des produits de test, voici des suggestions :

#### 1. **Smartphone Samsung Galaxy**
- **Catégorie** : Smartphones
- **Prix** : 250000 XOF
- **Description** : Smartphone dernière génération avec écran AMOLED
- **Images suggérées** : Photos du téléphone sous différents angles

#### 2. **Chemise Wax Africaine**
- **Catégorie** : Vêtements
- **Prix** : 15000 XOF
- **Description** : Chemise traditionnelle en tissu wax togolais
- **Images suggérées** : Photos de la chemise portée et à plat

#### 3. **Café Togolais Premium**
- **Catégorie** : Café
- **Prix** : 8000 XOF
- **Description** : Café arabica cultivé dans les montagnes du Togo
- **Images suggérées** : Paquet de café, grains, tasse de café

## 🎨 Spécifications Techniques

### Formats d'Images Optimaux
- **JPG** : Pour les photos de produits (recommandé)
- **PNG** : Pour les images avec transparence
- **WebP** : Pour les meilleures performances (moderne)

### Dimensions Recommandées
- **Image principale** : 800x600px (ratio 4:3)
- **Images secondaires** : 600x450px (ratio 4:3)
- **Images carrées** : 500x500px (pour grilles)

### Optimisation
- **Compression** : 80-90% pour JPG
- **Taille fichier** : Maximum 2MB par image
- **Résolution** : 72 DPI pour le web

## Formats supportés

- JPG/JPEG (recommandé pour les photos)
- PNG (recommandé pour les logos/illustrations)
- WebP (recommandé pour les performances)

## Optimisation

Pour de meilleures performances, optimisez vos images avec des outils comme :
- TinyPNG (en ligne)
- ImageOptim (Mac)
- GIMP (gratuit, multiplateforme)

## Fallback

Si aucune image n'est fournie, un placeholder coloré s'affichera automatiquement avec le nom du produit.
