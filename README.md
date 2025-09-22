# Fawass Django - Application Web Dynamique

## 📋 Description

Application web Django pour l'entreprise togolaise Fawass. Version dynamique avec base de données, interface d'administration et gestion complète des produits et contacts.

## 🚀 Installation Rapide

```bash
# Installer les dépendances
pip install -r requirements.txt

# Appliquer les migrations
python manage.py migrate

# Créer un superutilisateur (optionnel)
python manage.py createsuperuser

# Lancer le serveur
python manage.py runserver
```

**Accès** : http://127.0.0.1:8000/

## 🏗️ Structure du Projet

```
awass_django/
│
├── fawass_project/          # Configuration Django
│   ├── settings.py          # Paramètres de l'application
│   ├── urls.py             # URLs principales
│   ├── wsgi.py             # Configuration WSGI
│   └── asgi.py             # Configuration ASGI
│
├── fawass_app/             # Application principale
│   ├── models.py           # Modèles de données
│   ├── views.py            # Vues/Contrôleurs
│   ├── urls.py             # URLs de l'app
│   ├── admin.py            # Configuration admin
│   ├── forms.py            # Formulaires Django
│   └── migrations/         # Migrations de base de données
│
├── templates/              # Templates HTML
│   ├── base.html           # Template de base
│   ├── index.html          # Page d'accueil
│   ├── products.html       # Liste des produits
│   ├── product_detail.html # Détail d'un produit
│   ├── apropos.html        # Page à propos
│   └── contact.html        # Page de contact
│
├── static/                 # Fichiers statiques
│   ├── css/style.css       # Styles CSS
│   ├── js/script.js        # JavaScript
│   └── images/             # Images du site
│       ├── hero/           # Images du carrousel
│       └── products/       # Images des produits
│
├── media/                  # Fichiers uploadés
│   └── products/           # Images des produits uploadées
│
├── manage.py               # Script de gestion Django
└── requirements.txt        # Dépendances Python
```

## 🎯 Fonctionnalités

### ✅ Fonctionnalités Implémentées

#### Interface Publique
- **Page d'accueil** avec carrousel héro (5 slides)
- **Catalogue produits** avec filtrage par catégorie
- **Pages détail produit** avec images multiples
- **Page à propos** de l'entreprise
- **Formulaire de contact** avec sauvegarde en BDD
- **Design responsive** (mobile, tablet, desktop)

#### Carrousel Héro Avancé
- 5 slides personnalisés avec contenu unique
- Navigation automatique (5 secondes par slide)
- Contrôles manuels (flèches, indicateurs)
- Support tactile (swipe sur mobile)
- Pause au survol de la souris
- Animations fluides et responsive

#### Interface d'Administration
- **Gestion des produits** (CRUD complet)
- **Gestion des catégories** 
- **Upload d'images multiples** par produit
- **Consultation des messages** de contact
- **Interface Django Admin** personnalisée

#### Base de Données
- **Modèle Product** : nom, description, prix, catégorie, images
- **Modèle Category** : organisation des produits
- **Modèle Contact** : messages des visiteurs
- **Modèle ProductImage** : images multiples par produit

## 📱 Pages Disponibles

### Pages Publiques
- **/** - Page d'accueil avec carrousel et produits phares
- **/produits/** - Catalogue complet avec filtres
- **/produit/\<slug\>/** - Détail d'un produit spécifique
- **/apropos/** - Présentation de l'entreprise Fawass
- **/contact/** - Formulaire de contact

### Interface d'Administration
- **/admin/** - Interface d'administration Django

## 🛠️ Technologies Utilisées

### Backend
- **Django 5.2.5** - Framework web Python
- **SQLite** - Base de données (développement)
- **Pillow** - Traitement d'images
- **Python 3.8+** - Langage de programmation

### Frontend
- **HTML5** - Structure sémantique
- **CSS3** - Styles avec Flexbox/Grid
- **JavaScript Vanilla** - Interactions côté client
- **Google Fonts** - Police Poppins

### Fonctionnalités Avancées
- **Django Admin** - Interface d'administration
- **Django Forms** - Validation des formulaires
- **Django ORM** - Gestion de base de données
- **Media Files** - Upload et gestion d'images
- **Responsive Design** - Adaptation multi-écrans

## 🎨 Carrousel Héro - Guide Complet

### Configuration des Slides

Le carrousel contient 5 slides thématiques :

1. **Slide 1** - "Bienvenue chez Fawass"
   - Message d'accueil général
   - CTA vers produits et à propos

2. **Slide 2** - "Produits de Qualité"
   - Focus sur la qualité des produits
   - CTA vers catalogue et contact

3. **Slide 3** - "Service Excellence"
   - Mise en avant du service client
   - CTA vers contact et équipe

4. **Slide 4** - "Innovation Technologique"
   - Focus sur les smartphones et high-tech
   - CTA vers catégorie smartphones

5. **Slide 5** - "Tradition Togolaise"
   - Produits locaux (café, artisanat)
   - CTA vers café togolais et histoire

### Images Requises
Placez ces images dans `/static/images/hero/` :
- `hero-slide-1.jpg` - Image d'accueil générale
- `hero-slide-2.jpg` - Produits de qualité
- `hero-slide-3.jpg` - Service client
- `hero-slide-4.jpg` - Technologies/smartphones
- `hero-slide-5.jpg` - Produits togolais/café

### Fonctionnalités Techniques
- **Auto-défilement** : 5 secondes par slide
- **Navigation manuelle** : Flèches et indicateurs
- **Support tactile** : Swipe gauche/droite
- **Responsive** : Adapté à tous les écrans
- **Pause intelligente** : Arrêt au survol

## 🔧 Configuration

### Variables d'Environnement
Créez un fichier `.env` (optionnel) :
```env
SECRET_KEY=votre_clé_secrète_très_longue_et_complexe
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

### Base de Données
```python
# settings.py - Configuration par défaut (SQLite)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

### Fichiers Statiques
```python
# settings.py
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

## 📊 Modèles de Données

### Product (Produit)
```python
class Product(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.ForeignKey(Category)
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
```

### Category (Catégorie)
```python
class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
```

### Contact (Message de Contact)
```python
class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    product = models.ForeignKey(Product, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
```

## 🚀 Commandes Utiles

### Développement
```bash
# Lancer le serveur de développement
python manage.py runserver

# Créer des migrations
python manage.py makemigrations

# Appliquer les migrations
python manage.py migrate

# Créer un superutilisateur
python manage.py createsuperuser

# Collecter les fichiers statiques
python manage.py collectstatic
```

### Base de Données
```bash
# Réinitialiser la base de données
python manage.py flush

# Shell Django interactif
python manage.py shell

# Dump des données
python manage.py dumpdata > backup.json

# Restaurer des données
python manage.py loaddata backup.json
```

## 🎯 Utilisation de l'Administration

### Accès Admin
1. Créer un superutilisateur : `python manage.py createsuperuser`
2. Accéder à : http://127.0.0.1:8000/admin/
3. Se connecter avec les identifiants créés

### Gestion des Produits
1. **Ajouter un produit** :
   - Aller dans "Products" → "Add Product"
   - Remplir les informations (nom, description, prix)
   - Sélectionner une catégorie
   - Cocher "Is featured" pour l'afficher sur l'accueil
   - Sauvegarder

2. **Ajouter des images** :
   - Aller dans "Product images" → "Add Product image"
   - Sélectionner le produit
   - Uploader l'image
   - Cocher "Is main" pour l'image principale

### Gestion des Catégories
1. Créer des catégories dans "Categories"
2. Utiliser des slugs simples (ex: "smartphones", "vetements")
3. Ajouter une description pour le SEO

## 🔍 Dépannage

### Erreurs Communes

#### Erreur de Migration
```bash
# Supprimer les migrations et recréer
rm fawass_app/migrations/00*.py
python manage.py makemigrations
python manage.py migrate
```

#### Images ne s'affichent pas
```python
# Vérifier dans settings.py
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Vérifier dans urls.py principal
from django.conf.urls.static import static
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

#### Erreur de fichiers statiques
```bash
# Collecter les fichiers statiques
python manage.py collectstatic --clear
```

## 📈 Optimisations

### Performance
- Images optimisées (WebP recommandé)
- Cache des templates Django
- Compression CSS/JS en production
- CDN pour les fichiers statiques

### SEO
- URLs optimisées avec slugs
- Meta descriptions dynamiques
- Sitemap XML automatique
- Schema.org pour les produits

### Sécurité
- CSRF protection activée
- Validation des formulaires
- Sanitisation des uploads
- HTTPS en production

## 🚀 Déploiement

### Développement Local
```bash
python manage.py runserver
```

### Production (Exemple avec Heroku)
```bash
# Installer gunicorn
pip install gunicorn

# Créer Procfile
echo "web: gunicorn fawass_project.wsgi" > Procfile

# Configurer les variables d'environnement
# Déployer sur Heroku
```

## 📞 Support

### Contact Technique
- **Documentation Django** : https://docs.djangoproject.com/
- **Logs d'erreur** : Vérifier la console du serveur
- **Debug** : Activer `DEBUG=True` en développement

### Contact Fawass
- **Email** : contact@fawass.tg
- **Téléphone** : +228 XX XX XX XX
- **Adresse** : Lomé, Togo

---

## 📄 Licence

© 2024 Fawass. Tous droits réservés.

**Application Django développée avec ❤️ pour Fawass au Togo**
