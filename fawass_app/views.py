from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Product, Category, Contact
from .forms import ContactForm, ProductFilterForm

def index(request):
    """Page d'accueil"""
    featured_products = Product.objects.filter(is_featured=True, is_active=True)[:3]
    context = {
        'featured_products': featured_products,
    }
    return render(request, 'index.html', context)

def products(request):
    """Page des produits avec filtres"""
    products_list = Product.objects.filter(is_active=True)
    categories = Category.objects.all()
    
    # Filtrage par catégorie
    category_filter = request.GET.get('category')
    if category_filter:
        products_list = products_list.filter(category__slug=category_filter)
    
    # Recherche
    search_query = request.GET.get('search')
    if search_query:
        products_list = products_list.filter(
            Q(name__icontains=search_query) | 
            Q(description__icontains=search_query)
        )
    
    # Pagination
    paginator = Paginator(products_list, 12)
    page_number = request.GET.get('page')
    products = paginator.get_page(page_number)
    
    context = {
        'products': products,
        'categories': categories,
        'current_category': category_filter,
        'search_query': search_query,
    }
    return render(request, 'produits.html', context)

def product_detail(request, slug):
    """Détail d'un produit"""
    product = get_object_or_404(Product, slug=slug, is_active=True)
    related_products = Product.objects.filter(
        category=product.category, 
        is_active=True
    ).exclude(id=product.id)[:4]
    
    context = {
        'product': product,
        'related_products': related_products,
    }
    return render(request, 'product_detail.html', context)

def about(request):
    """Page à propos"""
    return render(request, 'apropos.html')

def contact(request):
    """Page de contact avec formulaire"""
    product_slug = request.GET.get('produit')
    product = None
    
    if product_slug:
        try:
            product = Product.objects.get(slug=product_slug)
        except Product.DoesNotExist:
            pass
    
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact = form.save(commit=False)
            if product:
                contact.product = product
            contact.save()
            
            messages.success(request, 'Votre message a été envoyé avec succès ! Nous vous répondrons dans les plus brefs délais.')
            return redirect('contact')
    else:
        initial_data = {}
        if product:
            initial_data = {
                'subject': 'commande',
                'message': f'Bonjour,\n\nJe suis intéressé(e) par le produit suivant :\n\nProduit : {product.name}\n\nPourriez-vous me donner plus d\'informations sur ce produit, son prix et les modalités de commande ?\n\nMerci d\'avance pour votre réponse.\n\nCordialement.'
            }
        form = ContactForm(initial=initial_data)
    
    context = {
        'form': form,
        'product': product,
    }
    return render(request, 'contact.html', context)