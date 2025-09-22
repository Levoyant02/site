from django import forms
from .models import Contact, Product, Category

class ContactForm(forms.ModelForm):
    SUBJECT_CHOICES = [
        ('information', 'Demande d\'information'),
        ('commande', 'Passer une commande'),
        ('livraison', 'Question sur la livraison'),
        ('produit', 'Question sur un produit'),
        ('reclamation', 'Réclamation'),
        ('autre', 'Autre'),
    ]
    
    subject = forms.ChoiceField(choices=SUBJECT_CHOICES, widget=forms.Select(attrs={
        'class': 'form-control',
        'id': 'subject'
    }))
    
    consent = forms.BooleanField(required=True, widget=forms.CheckboxInput(attrs={
        'id': 'consent'
    }))
    
    class Meta:
        model = Contact
        fields = ['name', 'email', 'phone', 'subject', 'message', 'consent']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'id': 'name',
                'placeholder': 'Votre nom complet'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'id': 'email',
                'placeholder': 'votre@email.com'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'id': 'phone',
                'placeholder': '+228 XX XX XX XX'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'id': 'message',
                'rows': 5,
                'placeholder': 'Décrivez votre demande en détail...'
            }),
        }

class ProductFilterForm(forms.Form):
    category = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        required=False,
        empty_label="Toutes les catégories"
    )
    search = forms.CharField(max_length=100, required=False)