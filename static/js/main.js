// Ayushvi - Main JavaScript File

// ==================== Utility Functions ====================

function showNotification(message, type = 'info') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type}`;
    alertDiv.textContent = message;
    alertDiv.style.position = 'fixed';
    alertDiv.style.top = '20px';
    alertDiv.style.right = '20px';
    alertDiv.style.zIndex = '9999';
    alertDiv.style.minWidth = '300px';
    
    document.body.appendChild(alertDiv);
    
    setTimeout(() => {
        alertDiv.remove();
    }, 3000);
}

function formatDate(date) {
    return new Intl.DateTimeFormat('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric'
    }).format(new Date(date));
}

function getMoodEmoji(score) {
    if (score >= 8) return '😊';
    if (score >= 6) return '🙂';
    if (score >= 4) return '😐';
    if (score >= 2) return '☹️';
    return '😔';
}

// ==================== Form Handling ====================

document.addEventListener('DOMContentLoaded', function() {
    // Add smooth scroll behavior
    document.documentElement.style.scrollBehavior = 'smooth';

    const navbar = document.getElementById('mainNavbar');
    const navLinks = document.querySelectorAll('#mainNav a');
    const currentPath = window.location.pathname;

    if (navbar) {
        const handleNavScroll = () => {
            if (window.scrollY > 12) {
                navbar.classList.add('scrolled');
            } else {
                navbar.classList.remove('scrolled');
            }
        };

        handleNavScroll();
        window.addEventListener('scroll', handleNavScroll, { passive: true });
    }

    navLinks.forEach((link) => {
        const href = link.getAttribute('href');
        if (href && href !== '#' && currentPath === href) {
            link.classList.add('active');
        }

        link.addEventListener('click', () => {
            const nav = document.getElementById('mainNav');
            if (nav && nav.classList.contains('show')) {
                nav.classList.remove('show');
            }
        });
    });
    
    // Handle form submissions with loading state
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function() {
            const buttons = form.querySelectorAll('button[type="submit"]');
            buttons.forEach(btn => {
                btn.disabled = true;
                btn.textContent = btn.textContent.includes('🔄') ? btn.textContent : '⏳ ' + btn.textContent;
            });
        });
    });
});

// ==================== API Helper ====================

async function apiCall(endpoint, method = 'GET', data = null) {
    try {
        const options = {
            method,
            headers: {
                'Content-Type': 'application/json'
            }
        };
        
        if (data) {
            options.body = JSON.stringify(data);
        }
        
        const response = await fetch(endpoint, options);
        
        if (!response.ok) {
            throw new Error(`API Error: ${response.status}`);
        }
        
        return await response.json();
    } catch (error) {
        console.error('API Call Error:', error);
        throw error;
    }
}

// ==================== Navigation ====================

function navigateTo(url) {
    window.location.href = url;
}

// ==================== Animations ====================

// Add fade-in animation to cards on load
window.addEventListener('load', function() {
    const cards = document.querySelectorAll('.card');
    cards.forEach((card, index) => {
        card.style.opacity = '0';
        card.style.animation = `fadeIn 0.6s ease-in-out forwards`;
        card.style.animationDelay = `${index * 0.1}s`;
    });
});

// Add CSS animations
if (!document.getElementById('animations-style')) {
    const style = document.createElement('style');
    style.id = 'animations-style';
    style.innerHTML = `
        @keyframes fadeIn {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        @keyframes slideIn {
            from {
                opacity: 0;
                transform: translateX(-20px);
            }
            to {
                opacity: 1;
                transform: translateX(0);
            }
        }
        
        @keyframes pulse {
            0%, 100% {
                opacity: 1;
            }
            50% {
                opacity: 0.5;
            }
        }
    `;
    document.head.appendChild(style);
}

// ==================== Responsive Features ====================

// Handle mobile menu toggle
function toggleMobileMenu() {
    const nav = document.getElementById('mainNav');
    if (nav) {
        nav.classList.toggle('show');
    }
}

// ==================== Local Storage Helper ====================

const Storage = {
    set: function(key, value) {
        try {
            localStorage.setItem(key, JSON.stringify(value));
        } catch (e) {
            console.error('Storage error:', e);
        }
    },
    
    get: function(key) {
        try {
            const value = localStorage.getItem(key);
            return value ? JSON.parse(value) : null;
        } catch (e) {
            console.error('Storage error:', e);
            return null;
        }
    },
    
    remove: function(key) {
        try {
            localStorage.removeItem(key);
        } catch (e) {
            console.error('Storage error:', e);
        }
    },
    
    clear: function() {
        try {
            localStorage.clear();
        } catch (e) {
            console.error('Storage error:', e);
        }
    }
};

// ==================== Console Welcome Message ====================

console.log(
    '%c🌿 Welcome to Ayushvi!',
    'font-size: 20px; font-weight: bold; color: #10b981;'
);
console.log(
    '%cPlant Health & Mood Tracking Application',
    'font-size: 14px; color: #6b7280;'
);
console.log(
    '%cFor support, visit: hello@ayushvi.com',
    'font-size: 12px; color: #9ca3af;'
);
