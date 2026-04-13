"""
URL configuration for booking_saas project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from subscriptions.urls import webhook_urlpatterns
from django.views.generic import TemplateView
from django.contrib.sitemaps.views import sitemap
from booking_saas.sitemaps import StaticViewSitemap
from subscriptions.sitemaps import ProviderSitemap
from django.http import JsonResponse
import os

def health_check(request):
    """Health check endpoint for Koyeb and other platforms"""
    from django.db import connection
    try:
        # Test database connection
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
        
        return JsonResponse({
            'status': 'healthy',
            'database': 'connected',
            'platform': 'koyeb' if os.environ.get('KOYEB_ENVIRONMENT') else 'other'
        })
    except Exception as e:
        return JsonResponse({
            'status': 'unhealthy',
            'database': 'disconnected',
            'error': str(e)
        }, status=503)

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Health check endpoint for Koyeb
    path('health/', health_check, name='health_check'),
    
    # Landing page
    path('', TemplateView.as_view(template_name='landing.html'), name='home'),
    
    # Legal pages
    path('terms/', TemplateView.as_view(template_name='legal/terms.html'), name='terms_of_service'),
    path('privacy/', TemplateView.as_view(template_name='legal/privacy.html'), name='privacy_policy'),
    path('cancellation/', TemplateView.as_view(template_name='legal/cancellation.html'), name='cancellation_policy'),
    
    # App URLs
    path('accounts/', include('accounts.urls')),
    path('provider/', include('providers.urls')),
    path('providers/', include('providers.urls')),
    path('appointments/', include('appointments.urls')),
    path('pricing/', include('subscriptions.urls')),
    # Utils (DB media serving, etc.)
    path('', include('utils.urls')),
]

# Add webhook URLs (outside app namespace)
urlpatterns += webhook_urlpatterns

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# Customize admin site
admin.site.site_header = "BookingSaaS Admin"
admin.site.site_title = "BookingSaaS Admin Portal"
admin.site.index_title = "Welcome to BookingSaaS Administration"

sitemaps = {
    'static': StaticViewSitemap(),
    'providers': ProviderSitemap(),
}

urlpatterns += [
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
    path('robots.txt', TemplateView.as_view(template_name='robots.txt', content_type='text/plain')),
]
