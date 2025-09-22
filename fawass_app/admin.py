from django.contrib import admin
from .models import Category, Product, Contact, ProductImage

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']

    # Suppression des widgets/formulaires multi-images

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'is_featured', 'is_active', 'created_at']
    list_filter = ['category', 'is_featured', 'is_active', 'created_at']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ['is_featured', 'is_active']
    date_hierarchy = 'created_at'
    inlines = []
    fieldsets = (
        ('Informations générales', {
            'fields': ('name', 'slug', 'category', 'description')
        }),
        ('Prix et statut', {
            'fields': ('price', 'is_featured', 'is_active')
        }),
        ('Image', {
            'fields': ('image',),
            'description': 'Image du produit.'
        }),
    )

class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 2
    fields = ['image', 'alt_text', 'is_main', 'order', 'is_active']
    ordering = ['-is_main', 'order']

# Attacher l'inline après sa définition
ProductAdmin.inlines = [ProductImageInline]

    # Suppression de l'admin ProductImage car fonctionnalité multi-images retirée

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'product', 'is_read', 'created_at']
    list_filter = ['is_read', 'subject', 'created_at', 'product']
    search_fields = ['name', 'email', 'subject', 'message']
    readonly_fields = ['created_at']
    list_editable = ['is_read']
    date_hierarchy = 'created_at'
