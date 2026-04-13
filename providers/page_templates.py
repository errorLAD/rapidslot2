"""
Page Template Configuration System
Defines full-page templates for provider booking pages
Each template includes navbar, hero, sections, and footer with appointment section
"""

PAGE_TEMPLATES = {
    'gradient': {
        'name': 'Gradient',
        'description': 'Modern glassmorphism style full page',
        'category': 'modern',
        'icon': 'sparkles',
        'features': [
            'Glassmorphism effects',
            'Gradient backgrounds',
            'Modern animations',
            'Vibrant colors'
        ],
        'navbar': {
            'style': 'transparent-to-solid',
            'blur': True,
            'shadow': False,
        },
        'hero': {
            'layout': 'centered-with-background',
            'gradient': True,
            'animation': 'fade-in',
            'cta_style': 'gradient-button',
        },
        'sections': {
            'about': {
                'layout': 'card-grid',
                'animation': 'slide-up',
            },
            'services': {
                'layout': 'carousel',
                'animation': 'scale-up',
            },
            'gallery': {
                'layout': 'masonry',
                'animation': 'fade-in',
            },
        },
        'footer': {
            'style': 'gradient-footer',
            'background': 'dark-gradient',
        },
        'colors': {
            'primary': '#7c3aed',
            'secondary': '#a855f7',
            'accent': '#ec4899',
            'background': '#0f172a',
            'text': '#f8fafc',
        }
    },
    
    'split': {
        'name': 'Split',
        'description': 'Clean SaaS layout with sections',
        'category': 'saas',
        'icon': 'layout',
        'features': [
            'Two-column layouts',
            'Clean typography',
            'Spacious sections',
            'Professional appearance'
        ],
        'navbar': {
            'style': 'solid-white',
            'blur': False,
            'shadow': True,
        },
        'hero': {
            'layout': 'split-left-right',
            'gradient': False,
            'animation': 'none',
            'cta_style': 'solid-button',
        },
        'sections': {
            'about': {
                'layout': 'split-text-image',
                'animation': 'none',
            },
            'services': {
                'layout': 'grid-3-col',
                'animation': 'fade-in',
            },
            'gallery': {
                'layout': 'grid-2-col',
                'animation': 'fade-in',
            },
        },
        'footer': {
            'style': 'clean-footer',
            'background': 'light-gray',
        },
        'colors': {
            'primary': '#4f46e5',
            'secondary': '#6366f1',
            'accent': '#10b981',
            'background': '#ffffff',
            'text': '#1e293b',
        }
    },
    
    'centered': {
        'name': 'Centered',
        'description': 'Bold startup style full page',
        'category': 'startup',
        'icon': 'target',
        'features': [
            'Bold typography',
            'Centered layouts',
            'High contrast',
            'Startup energy'
        ],
        'navbar': {
            'style': 'minimal-dark',
            'blur': False,
            'shadow': False,
        },
        'hero': {
            'layout': 'centered-bold',
            'gradient': False,
            'animation': 'none',
            'cta_style': 'bold-button',
        },
        'sections': {
            'about': {
                'layout': 'centered-text',
                'animation': 'none',
            },
            'services': {
                'layout': 'grid-2-col-centered',
                'animation': 'fade-in',
            },
            'gallery': {
                'layout': 'grid-centered',
                'animation': 'none',
            },
        },
        'footer': {
            'style': 'minimal-footer',
            'background': 'dark-background',
        },
        'colors': {
            'primary': '#000000',
            'secondary': '#404040',
            'accent': '#ef4444',
            'background': '#fafafa',
            'text': '#000000',
        }
    },
}

# Customization Options
CUSTOMIZATION_OPTIONS = {
    'hero_color': {
        'property': 'hero_color',
        'label': 'Hero Section Color',
        'type': 'color',
        'description': 'Change the color of your hero section',
        'allowed_templates': ['gradient', 'split', 'centered'],
    },
    'primary_theme_color': {
        'property': 'primary_theme_color',
        'label': 'Primary Theme Color',
        'type': 'color',
        'description': 'Change the primary theme color',
        'allowed_templates': ['gradient', 'split', 'centered'],
    }
}

def get_template_config(template_name):
    """Get configuration for a specific template"""
    return PAGE_TEMPLATES.get(template_name, PAGE_TEMPLATES['gradient'])

def get_all_templates():
    """Get all available templates"""
    return PAGE_TEMPLATES

def get_template_list():
    """Get list of template choices for forms"""
    return [
        ('gradient', 'Gradient - Modern glassmorphism style full page'),
        ('split', 'Split - Clean SaaS layout with sections'),
        ('centered', 'Centered - Bold startup style full page'),
    ]

def apply_theme_color_to_template(template_config, color_value):
    """Apply theme color customization to a template"""
    config = template_config.copy()
    if 'colors' in config:
        config['colors']['primary'] = color_value
    return config
