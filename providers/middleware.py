"""
Middleware for subscription plan checking and trial management.
"""
import uuid
from django.utils import timezone
from django.contrib import messages
from django.conf import settings
from django.http import Http404
from django.shortcuts import redirect
from .models import ServiceProvider


class SubscriptionCheckMiddleware:
    """
    Middleware to check subscription status on each request.
    Handles plan downgrades when PRO subscription expires.
    """
    
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        # Check subscription status for authenticated providers
        if request.user.is_authenticated and hasattr(request.user, 'is_provider'):
            if request.user.is_provider and hasattr(request.user, 'provider_profile'):
                provider = request.user.provider_profile
                today = timezone.now().date()
                
                # Check if PRO subscription has expired
                if provider.current_plan == 'pro' and provider.plan_end_date:
                    if provider.plan_end_date < today:
                        provider.downgrade_to_free()
                        
                        # Show message only once per session
                        if not request.session.get('pro_expiry_shown'):
                            messages.warning(
                                request,
                                'Your PRO subscription has expired. You have been downgraded to the FREE plan.'
                            )
                            request.session['pro_expiry_shown'] = True
        
        response = self.get_response(request)
        return response


class CustomDomainMiddleware:
    """
    Middleware to handle custom domain routing for service providers.
    
    Simple CNAME implementation:
    1. Provider sets custom domain (e.g. www.thesalon.com)
    2. Provider points CNAME to our platform domain (e.g. web-production-200fb.up.railway.app)
    3. We extract the host from the request and try to match it.
    """
    
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        # Skip for static/media files but NOT admin, we will block admin later if it's a custom domain
        if request.path.startswith(('/static/', '/media/', '/.well-known/')):
            return self.get_response(request)
        
        # Initialize default values
        request.custom_domain_provider = None
        request.is_custom_domain = False
            
        host = request.get_host().split(':')[0].lower().strip()
        
        # Remove www prefix for checking
        check_host = host[4:] if host.startswith('www.') else host
        
        default_domain = getattr(settings, 'DEFAULT_DOMAIN', 'rapidslot.in')
        platform_domain = getattr(settings, 'PLATFORM_DOMAIN', 'dolphin-app-q3fvy.ondigitalocean.app')
        
        skip_hosts = [
            default_domain, 
            f'www.{default_domain}', 
            'localhost', 
            '127.0.0.1', 
            'customers.' + default_domain,
            platform_domain,
            f'www.{platform_domain}'
        ]
        
        if check_host in skip_hosts or host.endswith('.up.railway.app') or host.endswith('.ondigitalocean.app') or host.endswith('.koyeb.app'):
            return self.get_response(request)
            
        # Helper function to process custom domain request
        def process_custom_domain(provider):
            request.custom_domain_provider = provider
            request.is_custom_domain = True
            
            # Allow path strictly necessary for booking flow
            allowed_prefixes = ('/api/', '/booking/success/', '/book/')
            
            if request.path == '/' or request.path == '':
                # Rewrite the URL path internally to the booking page
                from django.urls import reverse
                booking_url = reverse('appointments:public_booking', kwargs={'slug': provider.unique_booking_url})
                request.path_info = booking_url
                return None # Let the request continue with the new path_info
            elif request.path.startswith(allowed_prefixes):
                # Allowed paths, proceed normally
                return None
            else:
                # Disallow all other paths (e.g. /admin/, /accounts/) for security
                # Redirect them to the main platform domain
                # We need to construct the URL for the main domain
                scheme = request.scheme
                main_url = f"{scheme}://{default_domain}{request.path}"
                return redirect(main_url)
                
        # Try finding provider by custom domain
        try:
            provider = ServiceProvider.objects.get(custom_domain__iexact=check_host, is_active=True)
            response_redirect = process_custom_domain(provider)
            if response_redirect:
                return response_redirect
        except ServiceProvider.DoesNotExist:
            # Try with www prefix
            try:
                provider = ServiceProvider.objects.get(custom_domain__iexact=f'www.{check_host}', is_active=True)
                response_redirect = process_custom_domain(provider)
                if response_redirect:
                    return response_redirect
            except ServiceProvider.DoesNotExist:
                # No provider found for this custom domain, 404 or let it pass?
                # Best to let it pass so it hits standard 404 or home page if domain is mapped but no provider exists yet
                pass
        
        response = self.get_response(request)
        return response
