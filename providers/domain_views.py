import re
from django.db import IntegrityError
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.views.decorators.http import require_http_methods
from django.conf import settings
from django.core.exceptions import PermissionDenied


@login_required
def custom_domain_page(request):
    """
    Dedicated page for managing custom domain settings.
    Simple CNAME-based functionality.
    """
    if not hasattr(request.user, 'is_provider') or not request.user.is_provider:
        raise PermissionDenied("You don't have permission to access this page.")
    
    provider = request.user.provider_profile
    is_pro = provider.has_pro_features()
    
    if not is_pro:
        messages.info(request, 'Custom domains are only available for PRO users. Upgrade to PRO to use this feature.')
    
    # Build the provider-specific CNAME target using their subdomain on rapidslot.in
    # e.g., "your-salon.rapidslot.in" instead of "dolphin-app-q3fvy.ondigitalocean.app"
    subdomain_base = getattr(settings, 'PROVIDER_SUBDOMAIN_BASE', getattr(settings, 'DEFAULT_DOMAIN', 'rapidslot.in'))
    provider_slug = provider.unique_booking_url
    cname_target = f"{provider_slug}.{subdomain_base}"
    
    context = {
        'provider': provider,
        'cname_target': cname_target,
        'is_pro': is_pro,
    }
    
    return render(request, 'providers/custom_domain.html', context)


@login_required
@require_http_methods(['POST'])
def update_custom_domain(request):
    """
    Handle adding or updating a custom domain.
    Only available for PRO users.
    """
    if not hasattr(request.user, 'is_provider') or not request.user.is_provider:
        raise PermissionDenied("You don't have permission to perform this action.")
    
    provider = request.user.provider_profile
    
    if not provider.has_pro_features():
        messages.warning(request, 'Custom domains are only available on the PRO plan. Please upgrade to continue.')
        return redirect('subscriptions:upgrade_to_pro')
    
    domain = request.POST.get('custom_domain', '').strip().lower()
    
    # Remove protocol if entered
    domain = domain.replace('https://', '').replace('http://', '').strip('/')
    
    if domain:
        # Validate domain format
        domain_regex = re.compile(
            r'^(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z0-9][a-z0-9-]{0,61}[a-z0-9]$',
            re.IGNORECASE
        )
        if not domain_regex.match(domain):
            messages.error(request, 'Please enter a valid domain name (e.g. www.thesalon.com)')
            return redirect('providers:custom_domain')
            
    provider.custom_domain = domain if domain else None
    
    try:
        provider.save(update_fields=['custom_domain'])
    except IntegrityError:
        messages.error(request, f'The domain "{domain}" is already registered to another account.')
        return redirect('providers:custom_domain')
    except Exception as e:
        messages.error(request, f'An error occurred: {str(e)}')
        return redirect('providers:custom_domain')
    
    if domain:
        subdomain_base = getattr(settings, 'PROVIDER_SUBDOMAIN_BASE', getattr(settings, 'DEFAULT_DOMAIN', 'rapidslot.in'))
        provider_slug = provider.unique_booking_url
        cname_target = f"{provider_slug}.{subdomain_base}"
        messages.success(request, f'Custom domain "{domain}" saved! Please add a CNAME record pointing to {cname_target}.')
    else:
        messages.success(request, 'Custom domain removed successfully.')
        
    return redirect('providers:custom_domain')


@login_required
@require_http_methods(['POST'])
def remove_domain(request):
    """
    Remove a custom domain from the provider's account.
    """
    if not hasattr(request.user, 'is_provider') or not request.user.is_provider:
        raise PermissionDenied("You don't have permission to perform this action.")
    
    provider = request.user.provider_profile
    
    domain = provider.custom_domain
    
    # Clear the custom domain
    provider.custom_domain = None
    provider.save(update_fields=['custom_domain'])
    
    if domain:
        messages.success(request, f'Domain "{domain}" has been removed successfully.')
    else:
        messages.info(request, "No custom domain was set.")
        
    return redirect('providers:custom_domain')
