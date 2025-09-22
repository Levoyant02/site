from django.core.management.base import BaseCommand
from django.utils.text import slugify
from fawass_app.models import Category, Product

class Command(BaseCommand):
    help = 'Ajouter 3 produits spécifiques pour Fawass'

    def handle(self, *args, **options):
        # Créer les catégories si elles n'existent pas
        categories_data = [
            {'name': 'Électronique', 'description': 'Appareils électroniques et gadgets modernes'},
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

        # Ajouter 3 produits spécifiques
        products_data = [
            {
                'name': 'Smartphone Samsung Galaxy',
                'category': 'Électronique',
                'description': 'Smartphone Samsung Galaxy dernière génération avec écran AMOLED, appareil photo 108MP et batterie longue durée. Parfait pour rester connecté au quotidien.',
                'price': 450000,  # 450,000 XOF
                'is_featured': True
            },
            {
                'name': 'Chemise Wax Africaine',
                'category': 'Mode & Accessoires',
                'description': 'Magnifique chemise en tissu wax authentique avec motifs traditionnels africains. Confectionnée au Togo par des artisans locaux. Disponible en plusieurs tailles.',
                'price': 25000,   # 25,000 XOF
                'is_featured': True
            },
            {
                'name': 'Café Togolais Premium',
                'category': 'Alimentaire',
                'description': 'Café arabica 100% togolais cultivé dans les montagnes de Kpalimé. Torréfié artisanalement pour révéler tous ses arômes. Sachet de 500g.',
                'price': 8000,    # 8,000 XOF
                'is_featured': True
            }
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
                        'price': prod_data['price'],
                        'is_featured': prod_data['is_featured'],
                        'is_active': True
                    }
                )
                if created:
                    self.stdout.write(f'✅ Produit créé: {product.name} - {product.price:,.0f} XOF')
                else:
                    self.stdout.write(f'ℹ️  Produit existe déjà: {product.name}')
            except Category.DoesNotExist:
                self.stdout.write(f'❌ Catégorie non trouvée: {prod_data["category"]}')

        self.stdout.write(
            self.style.SUCCESS('🎉 3 produits ajoutés avec succès!')
        )
        
        # Afficher un résumé
        total_products = Product.objects.count()
        featured_products = Product.objects.filter(is_featured=True).count()
        
        self.stdout.write(f'📊 Résumé:')
        self.stdout.write(f'   • Total produits: {total_products}')
        self.stdout.write(f'   • Produits vedettes: {featured_products}')
        self.stdout.write(f'   • Catégories: {Category.objects.count()}')
