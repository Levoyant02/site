// Fawass Website JavaScript
// Toutes les fonctionnalités interactives du site

document.addEventListener('DOMContentLoaded', function() {
    // Initialisation de toutes les fonctionnalités
    initMobileNavigation();
    initSmoothScrolling();
    initContactForm();
    initProductFilters();
    initAnimations();
    initScrollEffects();
    initProductPreFill();
});

// ===== NAVIGATION MOBILE =====
function initMobileNavigation() {
    const mobileMenu = document.getElementById('mobile-menu');
    const navMenu = document.querySelector('.nav-menu');
    
    if (mobileMenu && navMenu) {
        mobileMenu.addEventListener('click', function() {
            // Toggle du menu mobile
            mobileMenu.classList.toggle('active');
            navMenu.classList.toggle('active');
            
            // Empêcher le scroll du body quand le menu est ouvert
            document.body.style.overflow = navMenu.classList.contains('active') ? 'hidden' : '';
        });

        // Fermer le menu quand on clique sur un lien
        const navLinks = document.querySelectorAll('.nav-link');
        navLinks.forEach(link => {
            link.addEventListener('click', () => {
                mobileMenu.classList.remove('active');
                navMenu.classList.remove('active');
                document.body.style.overflow = '';
            });
        });

        // Fermer le menu quand on clique en dehors
        document.addEventListener('click', function(e) {
            if (!mobileMenu.contains(e.target) && !navMenu.contains(e.target)) {
                mobileMenu.classList.remove('active');
                navMenu.classList.remove('active');
                document.body.style.overflow = '';
            }
        });
    }
}

// ===== SMOOTH SCROLLING =====
function initSmoothScrolling() {
    // Smooth scroll pour tous les liens d'ancrage
    const links = document.querySelectorAll('a[href^="#"]');
    
    links.forEach(link => {
        link.addEventListener('click', function(e) {
            const href = this.getAttribute('href');
            
            if (href === '#') return;
            
            const target = document.querySelector(href);
            if (target) {
                e.preventDefault();
                
                const headerHeight = document.querySelector('.header').offsetHeight;
                const targetPosition = target.offsetTop - headerHeight;
                
                window.scrollTo({
                    top: targetPosition,
                    behavior: 'smooth'
                });
            }
        });
    });
}

// ===== VALIDATION DU FORMULAIRE DE CONTACT =====
function initContactForm() {
    const contactForm = document.getElementById('contactForm');
    
    if (!contactForm) return;
    
    const formFields = {
        name: {
            element: document.getElementById('name'),
            error: document.getElementById('nameError'),
            validate: validateName
        },
        email: {
            element: document.getElementById('email'),
            error: document.getElementById('emailError'),
            validate: validateEmail
        },
        phone: {
            element: document.getElementById('phone'),
            error: document.getElementById('phoneError'),
            validate: validatePhone
        },
        subject: {
            element: document.getElementById('subject'),
            error: document.getElementById('subjectError'),
            validate: validateSubject
        },
        message: {
            element: document.getElementById('message'),
            error: document.getElementById('messageError'),
            validate: validateMessage
        },
        consent: {
            element: document.getElementById('consent'),
            error: document.getElementById('consentError'),
            validate: validateConsent
        }
    };

    // Validation en temps réel
    Object.keys(formFields).forEach(fieldName => {
        const field = formFields[fieldName];
        if (field.element) {
            field.element.addEventListener('blur', () => validateField(fieldName, formFields));
            field.element.addEventListener('input', () => clearError(field.error));
        }
    });

    // Soumission du formulaire
    contactForm.addEventListener('submit', function(e) {
        e.preventDefault();
        
        let isValid = true;
        
        // Valider tous les champs
        Object.keys(formFields).forEach(fieldName => {
            if (!validateField(fieldName, formFields)) {
                isValid = false;
            }
        });
        
        if (isValid) {
            submitForm(contactForm);
        } else {
            // Faire défiler vers le premier champ avec erreur
            const firstError = contactForm.querySelector('.error-message:not(:empty)');
            if (firstError) {
                firstError.scrollIntoView({ behavior: 'smooth', block: 'center' });
            }
        }
    });
}

// Fonctions de validation
function validateField(fieldName, formFields) {
    const field = formFields[fieldName];
    if (!field || !field.element) return true;
    
    const isValid = field.validate(field.element.value.trim());
    
    if (!isValid) {
        field.element.classList.add('error');
    } else {
        field.element.classList.remove('error');
        clearError(field.error);
    }
    
    return isValid;
}

function validateName(value) {
    const nameError = document.getElementById('nameError');
    if (!value) {
        showError(nameError, 'Le nom est obligatoire');
        return false;
    }
    if (value.length < 2) {
        showError(nameError, 'Le nom doit contenir au moins 2 caractères');
        return false;
    }
    if (!/^[a-zA-ZÀ-ÿ\s'-]+$/.test(value)) {
        showError(nameError, 'Le nom contient des caractères non valides');
        return false;
    }
    return true;
}

function validateEmail(value) {
    const emailError = document.getElementById('emailError');
    if (!value) {
        showError(emailError, 'L\'email est obligatoire');
        return false;
    }
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailRegex.test(value)) {
        showError(emailError, 'Veuillez entrer une adresse email valide');
        return false;
    }
    return true;
}

function validatePhone(value) {
    const phoneError = document.getElementById('phoneError');
    if (value && !/^[\+]?[0-9\s\-\(\)]{8,}$/.test(value)) {
        showError(phoneError, 'Veuillez entrer un numéro de téléphone valide');
        return false;
    }
    return true;
}

function validateSubject(value) {
    const subjectError = document.getElementById('subjectError');
    if (!value) {
        showError(subjectError, 'Veuillez choisir un sujet');
        return false;
    }
    return true;
}

function validateMessage(value) {
    const messageError = document.getElementById('messageError');
    if (!value) {
        showError(messageError, 'Le message est obligatoire');
        return false;
    }
    if (value.length < 10) {
        showError(messageError, 'Le message doit contenir au moins 10 caractères');
        return false;
    }
    return true;
}

function validateConsent(value) {
    const consentError = document.getElementById('consentError');
    const consentCheckbox = document.getElementById('consent');
    if (!consentCheckbox.checked) {
        showError(consentError, 'Vous devez accepter l\'utilisation de vos données');
        return false;
    }
    return true;
}

function showError(errorElement, message) {
    if (errorElement) {
        errorElement.textContent = message;
        errorElement.style.display = 'block';
    }
}

function clearError(errorElement) {
    if (errorElement) {
        errorElement.textContent = '';
        errorElement.style.display = 'none';
    }
}

// Soumission du formulaire
function submitForm(form) {
    const submitBtn = form.querySelector('.submit-btn');
    const btnText = submitBtn.querySelector('.btn-text');
    const btnLoading = submitBtn.querySelector('.btn-loading');
    const successMessage = document.getElementById('successMessage');
    
    // Afficher l'état de chargement
    submitBtn.classList.add('loading');
    submitBtn.disabled = true;
    
    // Simuler l'envoi (remplacer par vraie logique d'envoi)
    setTimeout(() => {
        // Masquer l'état de chargement
        submitBtn.classList.remove('loading');
        submitBtn.disabled = false;
        
        // Afficher le message de succès
        successMessage.classList.remove('hidden');
        
        // Réinitialiser le formulaire
        form.reset();
        
        // Faire défiler vers le message de succès
        successMessage.scrollIntoView({ behavior: 'smooth', block: 'center' });
        
        // Masquer le message après 5 secondes
        setTimeout(() => {
            successMessage.classList.add('hidden');
        }, 5000);
        
    }, 2000); // Simulation de 2 secondes d'envoi
}

// ===== FILTRES PRODUITS =====
function initProductFilters() {
    const filterButtons = document.querySelectorAll('.filter-btn');
    const productCards = document.querySelectorAll('.product-card');
    
    if (filterButtons.length === 0) return;
    
    filterButtons.forEach(button => {
        button.addEventListener('click', function() {
            const filter = this.getAttribute('data-filter');
            
            // Mettre à jour les boutons actifs
            filterButtons.forEach(btn => btn.classList.remove('active'));
            this.classList.add('active');
            
            // Filtrer les produits
            productCards.forEach(card => {
                const category = card.getAttribute('data-category');
                
                if (filter === 'all' || category === filter) {
                    card.style.display = 'block';
                    card.classList.add('fade-in');
                } else {
                    card.style.display = 'none';
                    card.classList.remove('fade-in');
                }
            });
        });
    });
}

// ===== ANIMATIONS =====
function initAnimations() {
    // Animation des cartes au survol
    const cards = document.querySelectorAll('.feature-card, .product-card, .value-card');
    
    cards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-10px)';
        });
        
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
        });
    });
    
    // Animation des boutons
    const buttons = document.querySelectorAll('.cta-button, .btn-secondary, .add-to-cart-btn');
    
    buttons.forEach(button => {
        button.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-2px)';
        });
        
        button.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
        });
    });
}

// ===== EFFETS DE SCROLL =====
function initScrollEffects() {
    // Header transparent/opaque selon le scroll
    const header = document.querySelector('.header');
    
    if (header) {
        window.addEventListener('scroll', function() {
            if (window.scrollY > 100) {
                header.style.backgroundColor = 'rgba(255, 255, 255, 0.95)';
                header.style.backdropFilter = 'blur(10px)';
            } else {
                header.style.backgroundColor = 'var(--secondary-color)';
                header.style.backdropFilter = 'none';
            }
        });
    }
    
    // Animation d'apparition des éléments au scroll
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };
    
    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('fade-in');
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);
    
    // Observer les éléments à animer
    const elementsToAnimate = document.querySelectorAll(
        '.feature-card, .product-card, .value-card, .faq-item, .contact-item'
    );
    
    elementsToAnimate.forEach(element => {
        observer.observe(element);
    });
}

// ===== FONCTIONS UTILITAIRES =====

// Debounce function pour optimiser les performances
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// Fonction pour détecter les appareils mobiles
function isMobile() {
    return window.innerWidth <= 768;
}

// Fonction pour gérer le redimensionnement de la fenêtre
window.addEventListener('resize', debounce(function() {
    // Fermer le menu mobile si on passe en desktop
    if (!isMobile()) {
        const mobileMenu = document.getElementById('mobile-menu');
        const navMenu = document.querySelector('.nav-menu');
        
        if (mobileMenu && navMenu) {
            mobileMenu.classList.remove('active');
            navMenu.classList.remove('active');
            document.body.style.overflow = '';
        }
    }
}, 250));

// ===== GESTION DES ERREURS =====
window.addEventListener('error', function(e) {
    console.error('Erreur JavaScript:', e.error);
});

// ===== FONCTIONNALITÉS SUPPLÉMENTAIRES =====

// Fonction pour copier du texte dans le presse-papiers
function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(function() {
        // Afficher une notification de succès
        showNotification('Copié dans le presse-papiers !');
    }).catch(function(err) {
        console.error('Erreur lors de la copie:', err);
    });
}

// Fonction pour afficher des notifications
function showNotification(message, type = 'success') {
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.textContent = message;
    
    // Styles inline pour la notification
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background-color: ${type === 'success' ? '#28a745' : '#dc3545'};
        color: white;
        padding: 12px 20px;
        border-radius: 8px;
        z-index: 10000;
        font-family: 'Poppins', sans-serif;
        font-weight: 500;
        box-shadow: 0 4px 12px rgba(0,0,0,0.2);
        transform: translateX(100%);
        transition: transform 0.3s ease;
    `;
    
    document.body.appendChild(notification);
    
    // Animation d'entrée
    setTimeout(() => {
        notification.style.transform = 'translateX(0)';
    }, 100);
    
    // Suppression automatique
    setTimeout(() => {
        notification.style.transform = 'translateX(100%)';
        setTimeout(() => {
            document.body.removeChild(notification);
        }, 300);
    }, 3000);
}

// Fonction pour valider les numéros de téléphone togolais
function validateTogoPhone(phone) {
    // Format: +228 XX XX XX XX ou 228 XX XX XX XX ou XX XX XX XX
    const togoPhoneRegex = /^(\+228|228)?[\s]?[0-9]{2}[\s]?[0-9]{2}[\s]?[0-9]{2}[\s]?[0-9]{2}$/;
    return togoPhoneRegex.test(phone.replace(/\s/g, ''));
}

// ===== PRÉ-REMPLISSAGE FORMULAIRE DEPUIS PRODUITS =====
function initProductPreFill() {
    // Vérifier si on est sur la page de contact
    if (!window.location.pathname.includes('contact.html')) return;
    
    // Récupérer les paramètres URL
    const urlParams = new URLSearchParams(window.location.search);
    const produit = urlParams.get('produit');
    
    if (produit) {
        // Pré-remplir le formulaire
        const subjectSelect = document.getElementById('subject');
        const messageTextarea = document.getElementById('message');
        
        if (subjectSelect) {
            subjectSelect.value = 'commande';
        }
        
        if (messageTextarea) {
            const message = `Bonjour,\n\nJe suis intéressé(e) par le produit suivant :\n\n` +
                          `Produit : ${decodeURIComponent(produit)}\n\n` +
                          `Pourriez-vous me donner plus d'informations sur ce produit, son prix et les modalités de commande ?\n\n` +
                          `Merci d'avance pour votre réponse.\n\nCordialement.`;
            
            messageTextarea.value = message;
        }
        
        // Faire défiler vers le formulaire
        const contactForm = document.getElementById('contactForm');
        if (contactForm) {
            setTimeout(() => {
                contactForm.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }, 500);
        }
        
        // Afficher une notification
        showNotification(`Formulaire pré-rempli pour : ${decodeURIComponent(produit)}`, 'success');
    }
}

// ===== GESTION DES BOUTONS PRODUITS =====
function initProductButtons() {
    const productButtons = document.querySelectorAll('.add-to-cart-btn');
    
    productButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            // Si c'est un lien, laisser le comportement par défaut
            if (this.tagName === 'A') return;
            
            // Si c'est un bouton, empêcher le comportement par défaut et rediriger
            e.preventDefault();
            
            // Récupérer les informations du produit depuis la carte parente
            const productCard = this.closest('.product-card');
            const productName = productCard.querySelector('h3').textContent;
            
            // Rediriger vers la page de contact avec les paramètres
            const contactUrl = `contact.html?produit=${encodeURIComponent(productName)}`;
            window.location.href = contactUrl;
        });
    });
}

// Initialisation complète du site
console.log('🚀 Site Fawass initialisé avec succès !');
console.log('📱 Navigation responsive activée');
console.log('✨ Animations et effets activés');
console.log('📝 Validation de formulaire activée');
console.log('🎯 Filtres produits activés');
console.log('🛒 Boutons de commande fonctionnels');
