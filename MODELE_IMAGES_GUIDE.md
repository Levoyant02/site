# 📊 Modèle Images Multiples - Guide Complet

## ✨ **Modèle ProductImage Amélioré !**

Le modèle Django pour la gestion des images multiples a été considérablement amélioré avec des fonctionnalités avancées et une logique métier robuste !

## 🎯 **Fonctionnalités Implementées**

### 📸 **Modèle ProductImage Complet**
```python
class ProductImage(models.Model):
    product = models.ForeignKey(Product, related_name='images')
    image = models.ImageField(upload_to='products/%Y/%m/')
    alt_text = models.CharField(max_length=200, blank=True)
    is_main = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)  # NOUVEAU
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)  # NOUVEAU
```

### 🔧 **Nouvelles Fonctionnalités**

#### **1. 🎛️ Gestion de Visibilité**
- **is_active** : Masquer/afficher des images sans les supprimer
- **Filtrage automatique** : Seules les images actives sont affichées
- **Mode admin** : Voir toutes les images (actives + inactives)

#### **2. 📁 Organisation Avancée**
- **Upload organisé** : `products/YYYY/MM/` (par année et mois)
- **Ordre unique** : `unique_together = [['product', 'order']]`
- **Auto-incrémentation** : Ordre automatique si non défini

#### **3. 🤖 Logique Automatique**
- **Première image = principale** : Automatiquement définie
- **Gestion de suppression** : Nouvelle image principale auto-assignée
- **Ordre intelligent** : Auto-incrémentation des positions

## 📋 **Méthodes du Modèle Product**

### **🖼️ Récupération d'Images**
```python
# Images actives seulement (pour le site)
product.get_all_images()           # Toutes les images actives
product.get_main_image()           # Image principale active
product.get_secondary_images()     # Images secondaires actives

# Toutes les images (pour l'admin)
product.get_all_images_admin()     # Toutes (actives + inactives)

# Compteurs
product.get_image_count()          # Nombre d'images actives
product.get_total_image_count()    # Nombre total d'images
product.has_multiple_images()      # Booléen : > 1 image active
```

### **📊 Nouvelles Méthodes ProductImage**
```python
# Propriétés utiles
image.is_first                     # Première image du produit
image.file_size                    # Taille en Ko

# Navigation
image.get_next_image()             # Image suivante
image.get_previous_image()         # Image précédente
```

## ⚙️ **Logique Métier Avancée**

### **1. 🎯 Sauvegarde Intelligente**
```python
def save(self, *args, **kwargs):
    # Gestion image principale unique
    if self.is_main:
        ProductImage.objects.filter(
            product=self.product, 
            is_main=True
        ).exclude(id=self.id).update(is_main=False)
    
    # Première image = automatiquement principale
    if not self.pk and not ProductImage.objects.filter(product=self.product).exists():
        self.is_main = True
    
    # Auto-incrémentation de l'ordre
    if self.order == 0 and not self.pk:
        max_order = ProductImage.objects.filter(product=self.product).aggregate(
            max_order=models.Max('order')
        )['max_order']
        self.order = (max_order or 0) + 1
```

### **2. 🗑️ Suppression Intelligente**
```python
def delete(self, *args, **kwargs):
    was_main = self.is_main
    product = self.product
    super().delete(*args, **kwargs)
    
    # Si image principale supprimée, assigner une nouvelle
    if was_main:
        first_remaining = ProductImage.objects.filter(product=product).first()
        if first_remaining:
            first_remaining.is_main = True
            first_remaining.save()
```

## 🎨 **Interface Admin Améliorée**

### **📋 Champs Disponibles**
```python
# Dans ProductImageInline
fields = [
    'image',        # Upload d'image
    'alt_text',     # Texte alternatif (SEO)
    'is_main',      # Image principale
    'order',        # Ordre d'affichage
    'is_active',    # Visibilité (NOUVEAU)
    'image_preview' # Aperçu (readonly)
]
```

### **🎯 Affichage Admin**
```python
def __str__(self):
    main_text = " (Principale)" if self.is_main else ""
    active_text = "" if self.is_active else " [Masquée]"
    return f"{self.product.name} - Image {self.order}{main_text}{active_text}"
```

## 📱 **Utilisation Pratique**

### **1. 📝 Ajouter des Images**
```python
# Via l'admin Django
1. Aller dans Produits → Modifier un produit
2. Descendre à "Images de produits"
3. Ajouter plusieurs images
4. Définir l'ordre (0, 1, 2, 3...)
5. Cocher "Image principale" pour une seule
6. Cocher "Actif" pour afficher sur le site
```

### **2. 🔄 Dans les Templates**
```django
<!-- Afficher toutes les images actives -->
{% for image in product.get_all_images %}
    <img src="{{ image.image.url }}" alt="{{ image.alt_text }}">
{% endfor %}

<!-- Vérifier s'il y a plusieurs images -->
{% if product.has_multiple_images %}
    <!-- Afficher le carrousel -->
{% else %}
    <!-- Afficher image simple -->
{% endif %}

<!-- Compteur d'images -->
<span>{{ product.get_image_count }} image{{ product.get_image_count|pluralize:"s" }}</span>
```

### **3. 💻 Dans les Vues**
```python
# Récupérer un produit avec ses images
product = Product.objects.prefetch_related('images').get(slug=slug)

# Filtrer les produits avec images
products_with_images = Product.objects.filter(images__isnull=False).distinct()

# Produits avec plusieurs images
products_with_gallery = Product.objects.annotate(
    image_count=Count('images', filter=Q(images__is_active=True))
).filter(image_count__gt=1)
```

## 🗃️ **Structure de Base de Données**

### **Table ProductImage**
```sql
CREATE TABLE productimage (
    id INTEGER PRIMARY KEY,
    product_id INTEGER REFERENCES product(id),
    image VARCHAR(100) NOT NULL,
    alt_text VARCHAR(200),
    is_main BOOLEAN DEFAULT FALSE,
    order INTEGER DEFAULT 0,
    is_active BOOLEAN DEFAULT TRUE,
    created_at DATETIME,
    updated_at DATETIME,
    
    UNIQUE(product_id, order)  -- Évite les doublons d'ordre
);
```

### **Index Recommandés**
```sql
-- Performance pour les requêtes fréquentes
CREATE INDEX idx_productimage_active ON productimage(is_active);
CREATE INDEX idx_productimage_main ON productimage(is_main);
CREATE INDEX idx_productimage_order ON productimage(product_id, order);
```

## 🚀 **Migration et Déploiement**

### **1. 📦 Appliquer les Migrations**
```bash
# Créer la migration
python manage.py makemigrations

# Appliquer la migration
python manage.py migrate
```

### **2. 🔄 Migration des Données Existantes**
```python
# Si vous avez des images existantes, script de migration
from fawass_app.models import Product, ProductImage

for product in Product.objects.all():
    if product.image:  # Si ancienne image existe
        # Créer une ProductImage à partir de l'ancienne image
        ProductImage.objects.create(
            product=product,
            image=product.image,
            is_main=True,
            order=0,
            is_active=True
        )
```

## 📊 **Avantages du Nouveau Modèle**

### **👨‍💼 Pour l'Administrateur**
- **Gestion flexible** : Masquer sans supprimer
- **Organisation claire** : Ordre automatique
- **Interface intuitive** : Badges visuels dans l'admin
- **Sécurité** : Logique métier robuste

### **🎯 Pour le Site Web**
- **Performance** : Seules les images actives sont chargées
- **SEO optimisé** : Textes alternatifs structurés
- **UX fluide** : Navigation entre images
- **Responsive** : Organisation par date dans les dossiers

### **💻 Pour les Développeurs**
- **API claire** : Méthodes explicites et documentées
- **Logique métier** : Gestion automatique des cas complexes
- **Extensibilité** : Facile d'ajouter de nouvelles fonctionnalités
- **Maintenance** : Code propre et bien structuré

## 🎯 **Cas d'Usage Avancés**

### **1. 🎨 Galerie Produit**
```python
# Récupérer toutes les images pour un carrousel
images = product.get_all_images()
main_image = product.get_main_image()
secondary_images = product.get_secondary_images()
```

### **2. 📱 API REST**
```python
# Sérializer pour API
class ProductImageSerializer(serializers.ModelSerializer):
    file_size = serializers.ReadOnlyField()
    is_first = serializers.ReadOnlyField()
    
    class Meta:
        model = ProductImage
        fields = ['image', 'alt_text', 'order', 'file_size', 'is_first']
```

### **3. 🔍 Recherche et Filtres**
```python
# Produits avec au moins X images
Product.objects.annotate(
    active_image_count=Count('images', filter=Q(images__is_active=True))
).filter(active_image_count__gte=3)

# Images récentes
recent_images = ProductImage.objects.filter(
    created_at__gte=timezone.now() - timedelta(days=30),
    is_active=True
).order_by('-created_at')
```

## ✅ **Checklist de Migration**

- ✅ **Modèle mis à jour** : Nouveaux champs ajoutés
- ✅ **Migration créée** : `makemigrations` exécuté
- ✅ **Admin amélioré** : Interface avec nouveaux champs
- ✅ **Templates adaptés** : Utilisation des nouvelles méthodes
- ✅ **Tests effectués** : Vérification du fonctionnement
- ⏳ **Migration à appliquer** : `python manage.py migrate`

## 🎉 **Résultat**

Votre modèle Django dispose maintenant d'un **système complet de gestion d'images multiples** avec :

- 🎯 **Logique métier robuste** et automatisée
- 📱 **Interface admin intuitive** avec aperçus
- ⚡ **Performance optimisée** avec filtrage actif/inactif
- 🔧 **Flexibilité maximale** pour tous les cas d'usage
- 📊 **API claire** pour les développeurs

**Votre système d'images multiples est maintenant prêt pour une utilisation professionnelle !** 🚀

---

**Note** : N'oubliez pas d'appliquer la migration avec `python manage.py migrate` pour activer les nouveaux champs en base de données.
