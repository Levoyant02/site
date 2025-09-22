from django.core.management.base import BaseCommand
from django.utils.text import slugify
from fawass_app.models import Category, Product

class Command(BaseCommand):
    help = 'Load sample data for Fawass website'

    def handle(self, *args, **options):
        # Créer les catégories
        categories_data = [
            {'name': 'Électronique', 'description': 'Appareils électroniques et gadgets modernes'},
            {'name': 'Maison & Jardin', 'description': 'Articles pour la maison et le jardinage'},
            {'name': 'Mode & Accessoires', 'description': 'Vêtements et accessoires de mode'},
            {'name': 'Alimentaire', 'description': 'Produits alimentaires locaux et importés'},
        ]

        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={
                    'slug': slugify(cat_data['name']),
                    'description': cat_data['description']
                }
            )
            if created:
                self.stdout.write(f'✅ Catégorie créée: {category.name}')

        # Créer les produits
        products_data = [
            # Électronique
            {
                'name': 'Smartphone Premium',
                'category': 'Électronique',
                'description': 'Smartphone dernière génération avec toutes les fonctionnalités modernes pour rester connecté.',
                'is_featured': True
            },
            {
                'name': 'Ordinateur Portable',
                'category': 'Électronique', 
                'description': 'Ordinateur portable performant pour le travail et les loisirs, avec une excellente autonomie.',
                'is_featured': False
            },
            {
                'name': 'Casque Audio Bluetooth',
                'category': 'Électronique',
                'description': 'Casque sans fil haute qualité avec réduction de bruit active pour une expérience audio immersive.',
                'is_featured': True
            },
            
            # Maison & Jardin
            {
                'name': 'Set de Cuisine Complet',
                'category': 'Maison & Jardin',
                'description': 'Ensemble d\'ustensiles de cuisine en acier inoxydable pour préparer tous vos plats préférés.',
                'is_featured': False
            },
            {
                'name': 'Kit de Jardinage',
                'category': 'Maison & Jardin',
                'description': 'Outils de jardinage professionnels pour entretenir votre jardin et cultiver vos plantes.',
                'is_featured': False
            },
            {
                'name': 'Parure de Lit Africaine',
                'category': 'Maison & Jardin',
                'description': 'Parure de lit avec motifs africains traditionnels, 100% coton pour un confort optimal.',
                'is_featured': True
            },
            
            # Mode & Accessoires
            {
                'name': 'Chemise Africaine Premium',
                'category': 'Mode & Accessoires',
                'description': 'Chemise traditionnelle africaine moderne, confectionnée avec des tissus de haute qualité.',
                'is_featured': False
            },
            {
                'name': 'Sac à Main Élégant',
                'category': 'Mode & Accessoires',
                'description': 'Sac à main en cuir véritable, parfait pour toutes les occasions avec un design intemporel.',
                'is_featured': False
            },
            
            # Alimentaire
            {
                'name': 'Riz Local Premium',
                'category': 'Alimentaire',
                'description': 'Riz de qualité supérieure cultivé localement au Togo, parfait pour tous vos plats traditionnels.',
                'is_featured': False
            },
            {
                'name': 'Huile de Palme Artisanale',
                'category': 'Alimentaire',
                'description': 'Huile de palme pure et naturelle, produite selon les méthodes traditionnelles togolaises.',
                'is_featured': False
            },
            {
                'name': 'Café Togolais Bio',
                'category': 'Alimentaire',
                'description': 'Café arabica cultivé dans les montagnes du Togo, torréfié artisanalement pour un goût unique.',
                'is_featured': False
            },
        ]

        for prod_data in products_data:
            try:
                category = Category.objects.get(name=prod_data['category'])
                product, created = Product.objects.get_or_create(
                    name=prod_data['name'],
                    defaults={
                        'slug': slugify(prod_data['name']),
                        'category': category,
                        'description': prod_data['description'],
                        'is_featured': prod_data['is_featured'],
                        'is_active': True
                    }
                )
                if created:
                    self.stdout.write(f'✅ Produit créé: {product.name}')
            except Category.DoesNotExist:
                self.stdout.write(f'❌ Catégorie non trouvée: {prod_data["category"]}')

        self.stdout.write(
            self.style.SUCCESS('🎉 Données d\'exemple chargées avec succès!')
        )
