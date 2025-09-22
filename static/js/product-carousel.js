// Carrousel de produits - Gestion des images multiples
let productCarousels = {};

// Initialisation des carrousels de produits
document.addEventListener('DOMContentLoaded', function() {
    const carousels = document.querySelectorAll('.product-carousel');
    
    carousels.forEach(carousel => {
        const productId = carousel.dataset.product;
        const slides = carousel.querySelectorAll('.product-slide');
        const indicators = carousel.querySelectorAll('.product-indicator');
        
        productCarousels[productId] = {
            currentSlide: 0,
            totalSlides: slides.length,
            slides: slides,
            indicators: indicators
        };
        
        // Auto-défilement pour les produits avec plusieurs images
        if (slides.length > 1) {
            startProductAutoSlide(productId);
            
            // Pause au survol
            carousel.addEventListener('mouseenter', () => stopProductAutoSlide(productId));
            carousel.addEventListener('mouseleave', () => startProductAutoSlide(productId));
        }
    });
});

// Fonction pour changer de slide
function changeProductSlide(productId, direction) {
    const carousel = productCarousels[productId];
    if (!carousel) return;
    
    // Retirer la classe active
    carousel.slides[carousel.currentSlide].classList.remove('active');
    carousel.indicators[carousel.currentSlide].classList.remove('active');
    
    // Calculer le nouveau slide
    carousel.currentSlide += direction;
    
    if (carousel.currentSlide >= carousel.totalSlides) {
        carousel.currentSlide = 0;
    } else if (carousel.currentSlide < 0) {
        carousel.currentSlide = carousel.totalSlides - 1;
    }
    
    // Ajouter la classe active
    carousel.slides[carousel.currentSlide].classList.add('active');
    carousel.indicators[carousel.currentSlide].classList.add('active');
    
    // Redémarrer l'auto-défilement
    restartProductAutoSlide(productId);
}

// Fonction pour aller à un slide spécifique
function goToProductSlide(productId, slideIndex) {
    const carousel = productCarousels[productId];
    if (!carousel) return;
    
    // Retirer la classe active
    carousel.slides[carousel.currentSlide].classList.remove('active');
    carousel.indicators[carousel.currentSlide].classList.remove('active');
    
    // Aller au slide demandé
    carousel.currentSlide = slideIndex;
    
    // Ajouter la classe active
    carousel.slides[carousel.currentSlide].classList.add('active');
    carousel.indicators[carousel.currentSlide].classList.add('active');
    
    // Redémarrer l'auto-défilement
    restartProductAutoSlide(productId);
}

// Auto-défilement des produits
function startProductAutoSlide(productId) {
    const carousel = productCarousels[productId];
    if (!carousel || carousel.totalSlides <= 1) return;
    
    carousel.autoSlideInterval = setInterval(() => {
        changeProductSlide(productId, 1);
    }, 4000); // Change toutes les 4 secondes
}

function stopProductAutoSlide(productId) {
    const carousel = productCarousels[productId];
    if (!carousel) return;
    
    if (carousel.autoSlideInterval) {
        clearInterval(carousel.autoSlideInterval);
        carousel.autoSlideInterval = null;
    }
}

function restartProductAutoSlide(productId) {
    stopProductAutoSlide(productId);
    startProductAutoSlide(productId);
}

// Support tactile pour mobile
document.addEventListener('DOMContentLoaded', function() {
    const carousels = document.querySelectorAll('.product-carousel');
    
    carousels.forEach(carousel => {
        const productId = carousel.dataset.product;
        let startX = 0;
        let endX = 0;
        
        carousel.addEventListener('touchstart', (e) => {
            startX = e.touches[0].clientX;
            stopProductAutoSlide(productId);
        });
        
        carousel.addEventListener('touchend', (e) => {
            endX = e.changedTouches[0].clientX;
            handleProductSwipe(productId, startX, endX);
            startProductAutoSlide(productId);
        });
    });
});

function handleProductSwipe(productId, startX, endX) {
    const swipeThreshold = 50;
    const diff = startX - endX;
    
    if (Math.abs(diff) > swipeThreshold) {
        if (diff > 0) {
            changeProductSlide(productId, 1); // Swipe gauche = slide suivant
        } else {
            changeProductSlide(productId, -1); // Swipe droite = slide précédent
        }
    }
}
