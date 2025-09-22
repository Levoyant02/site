

# Create your models here.
from django.db import models
from django.urls import reverse

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    
    class Meta:
        verbose_name_plural = "Categories"
    
    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    description = models.TextField()
    image = models.ImageField(upload_to='products/', blank=True, null=True)  # Image du produit
    price = models.DecimalField(max_digits=10, decimal_places=0, blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('product_detail', kwargs={'slug': self.slug})
    
    def get_main_image(self):
        """Retourne l'image principale si définie, sinon la première image, sinon le champ image."""
        # Si des images multiples existent, privilégier l'image principale
        if hasattr(self, 'images'):
            first_image = self.images.filter(is_main=True).first()
            if first_image:
                return first_image.image
            first_image = self.images.first()
            if first_image:
                return first_image.image
        # Sinon utiliser l'ancien champ image
        return self.image

    def get_all_images(self):
        """Retourne toutes les images du produit (multiples si présentes), triées."""
        if hasattr(self, 'images'):
            return self.images.all().order_by('-is_main', 'order', 'id')
        return []

    def has_multiple_images(self):
        return hasattr(self, 'images') and self.images.count() > 1

    def get_image_count(self):
        return self.images.count() if hasattr(self, 'images') else 0

    def get_secondary_images(self):
        if hasattr(self, 'images'):
            return self.images.filter(is_main=False).order_by('order', 'id')
        return []

class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='products/%Y/%m/')
    alt_text = models.CharField(max_length=200, blank=True)
    is_main = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-is_main', 'order', 'id']
        verbose_name = "Image de produit"
        verbose_name_plural = "Images de produits"

    def __str__(self):
        main_text = " (Principale)" if self.is_main else ""
        return f"{self.product.name} - Image {self.order}{main_text}"

    def save(self, *args, **kwargs):
        # Si définie comme principale, retirer le statut des autres images du produit
        if self.is_main and self.product_id:
            ProductImage.objects.filter(product=self.product, is_main=True).exclude(id=self.id).update(is_main=False)
        # Définir un ordre si 0 et nouvel objet
        if not self.pk and self.order == 0:
            max_order = ProductImage.objects.filter(product=self.product).aggregate(models.Max('order')).get('order__max')
            self.order = (max_order or 0) + 1
        super().save(*args, **kwargs)

class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, blank=True)
    consent = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.name} - {self.subject}"