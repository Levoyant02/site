from django.core.management.base import BaseCommand
from fawass_app.models import Product, ProductImage

class Command(BaseCommand):
    help = 'Ajouter des images multiples aux produits existants'

    def handle(self, *args, **options):
        # Données d'exemple pour les images multiples
        products_images = {
            'smartphone-samsung-galaxy': [
                {
                    'filename': 'smartphone-samsung-galaxy-1.jpg',
                    'alt_text': 'Samsung Galaxy - Vue de face',
                    'is_main': True,
                    'order': 1
                },
                {
                    'filename': 'smartphone-samsung-galaxy-2.jpg',
                    'alt_text': 'Samsung Galaxy - Vue de dos',
                    'is_main': False,
                    'order': 2
                },
                {
                    'filename': 'smartphone-samsung-galaxy-3.jpg',
                    'alt_text': 'Samsung Galaxy - Vue de profil',
                    'is_main': False,
                    'order': 3
                }
            ],
            'chemise-wax-africaine': [
                {
                    'filename': 'chemise-wax-africaine-1.jpg',
                    'alt_text': 'Chemise Wax - Vue complète',
                    'is_main': True,
                    'order': 1
                },
                {
                    'filename': 'chemise-wax-africaine-2.jpg',
                    'alt_text': 'Chemise Wax - Détail des motifs',
                    'is_main': False,
                    'order': 2
                },
                {
                    'filename': 'chemise-wax-africaine-3.jpg',
                    'alt_text': 'Chemise Wax - Vue portée',
                    'is_main': False,
                    'order': 3
                }
            ],
            'cafe-togolais-premium': [
                {
                    'filename': 'cafe-togolais-premium-1.jpg',
                    'alt_text': 'Café Togolais - Sachet 500g',
                    'is_main': True,
                    'order': 1
                },
                {
                    'filename': 'cafe-togolais-premium-2.jpg',
                    'alt_text': 'Café Togolais - Grains de café',
                    'is_main': False,
                    'order': 2
                },
                {
                    'filename': 'cafe-togolais-premium-3.jpg',
                    'alt_text': 'Café Togolais - Plantation',
                    'is_main': False,
                    'order': 3
                }
            ]
        }

        for product_slug, images_data in products_images.items():
            try:
                product = Product.objects.get(slug=product_slug)
                
                # Supprimer les anciennes images multiples s'il y en a
                ProductImage.objects.filter(product=product).delete()
                
                # Ajouter les nouvelles images
                for img_data in images_data:
                    # Note: Les fichiers images doivent être placés manuellement dans media/products/
                    image_path = f"products/{img_data['filename']}"
                    
                    product_image = ProductImage.objects.create(
                        product=product,
                        image=image_path,
                        alt_text=img_data['alt_text'],
                        is_main=img_data['is_main'],
                        order=img_data['order']
                    )
                    
                    status = "✅ (Principale)" if img_data['is_main'] else "✅"
                    self.stdout.write(f'{status} Image ajoutée: {product.name} - {img_data["alt_text"]}')
                    
            except Product.DoesNotExist:
                self.stdout.write(f'❌ Produit non trouvé: {product_slug}')

        self.stdout.write(
            self.style.SUCCESS('🎉 Images multiples ajoutées avec succès!')
        )
        
        # Afficher un résumé
        total_images = ProductImage.objects.count()
        products_with_images = Product.objects.filter(images__isnull=False).distinct().count()
        
        self.stdout.write(f'📊 Résumé:')
        self.stdout.write(f'   • Total images: {total_images}')
        self.stdout.write(f'   • Produits avec images: {products_with_images}')
        
        # Instructions pour les fichiers
        self.stdout.write(f'\n📁 Instructions:')
        self.stdout.write(f'   Placez les fichiers images dans: media/products/')
        self.stdout.write(f'   Fichiers requis:')
        for product_slug, images_data in products_images.items():
            for img_data in images_data:
                self.stdout.write(f'   - {img_data["filename"]}')
