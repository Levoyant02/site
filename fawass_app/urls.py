from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('produits/', views.products, name='products'),
    path('produit/<slug:slug>/', views.product_detail, name='product_detail'),
    path('apropos/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]