"""
Django settings for booking_saas project.
Multi-tenant appointment booking SaaS with freemium pricing.
testing image upaloda 
"""

from pathlib import Path
from decouple import config
import os
from urllib.parse import urlparse, parse_qsl
from dotenv import load_dotenv

load_dotenv()

import datetime

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = config('SECRET_KEY', default='django-insecure-change-this-in-production-12345')

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = config('DEBUG', default=True, cast=bool)

ALLOWED_HOSTS = [host.strip() for host in config('ALLOWED_HOSTS', default='localhost,127.0.0.1,dolphin-app-q3fvy.ondigitalocean.app,rapidslot.in,www.rapidslot.in').split(',')]

# Domain configuration
DEFAULT_DOMAIN = config('DEFAULT_DOMAIN', default='rapidslot.in')
DEFAULT_SCHEME = config('DEFAULT_SCHEME', default='https')
PLATFORM_DOMAIN = config('PLATFORM_DOMAIN', default='dolphin-app-q3fvy.ondigitalocean.app')

# ============================================================================
# HOSTING CONFIGURATION - Multi-Platform Support
# ============================================================================
# Supported platforms: DigitalOcean App Platform, Railway, Koyeb
# Each service provider gets their own unique subdomain and/or custom domain
# 
# Subdomain Examples (on rapidslot.in):
#   - ramesh-salon.rapidslot.in
#   - john-fitness.rapidslot.in
#   - okmentor.rapidslot.in
#
# Custom Domain Examples (provider's own domain):
#   - ramesh-salon.com
#   - john-fitness.com
#   - okmentor.in
#
# For each provider, they CNAME their custom domain to their subdomain
# Example: okmentor.in CNAME -> okmentor.rapidslot.in
#          okmentor.rapidslot.in CNAME -> your-app.platform-domain.com

# Base domain for provider subdomains
PROVIDER_SUBDOMAIN_BASE = config('PROVIDER_SUBDOMAIN_BASE', default=DEFAULT_DOMAIN)

# ============================================================================
# PLATFORM-SPECIFIC CONFIGURATIONS
# ============================================================================

# DigitalOcean App Platform Configuration
# Get your DigitalOcean App domain from: App Settings > Domains & HTTPS
# Example: my-booking-app-abc123.ondigitalocean.app
DIGITALOCEAN_APP_DOMAIN = config('DIGITALOCEAN_APP_DOMAIN', default='')

# Koyeb Configuration
# Koyeb automatically provides the domain via environment variables
KOYEB_APP_DOMAIN = config('KOYEB_PUBLIC_DOMAIN', default='')
if KOYEB_APP_DOMAIN and KOYEB_APP_DOMAIN not in ALLOWED_HOSTS:
    ALLOWED_HOSTS.append(KOYEB_APP_DOMAIN)

# Railway Configuration
# Railway automatically provides the domain via environment variables
if os.environ.get('RAILWAY_ENVIRONMENT'):
    ALLOWED_HOSTS = ['*']
    DEBUG = False

# Add platform domains to ALLOWED_HOSTS
if DIGITALOCEAN_APP_DOMAIN and DIGITALOCEAN_APP_DOMAIN not in ALLOWED_HOSTS:
    ALLOWED_HOSTS.append(DIGITALOCEAN_APP_DOMAIN)

# ============================================================================
# DEPRECATED: Cloudflare Settings (No Longer Used)
# ============================================================================
# These settings are kept for backward compatibility but are no longer used.
# We now use simple DNS records with DigitalOcean/Let's Encrypt instead.
CLOUDFLARE_API_TOKEN = config('CLOUDFLARE_API_TOKEN', default='')
CLOUDFLARE_ZONE_ID = config('CLOUDFLARE_ZONE_ID', default='')
CLOUDFLARE_ACCOUNT_ID = config('CLOUDFLARE_ACCOUNT_ID', default='')
CLOUDFLARE_CNAME_TARGET = config('CLOUDFLARE_CNAME_TARGET', default='customers.rapidslot.in')

# Add the default domain to ALLOWED_HOSTS if not already present
if DEFAULT_DOMAIN not in ALLOWED_HOSTS:
    ALLOWED_HOSTS.append(DEFAULT_DOMAIN)

# Allow all subdomains of the default domain (for provider subdomains)
ALLOWED_HOSTS.append(f'.{DEFAULT_DOMAIN}')

# ============================================================================
# CUSTOM DOMAIN SUPPORT - Multiple Providers with Independent Domains
# ============================================================================
# Each provider can have their own custom domain with independent SSL certificates
# DNS Setup:
#   1. Provider's domain CNAME -> provider-slug.rapidslot.in
#   2. provider-slug.rapidslot.in CNAME -> your-app.ondigitalocean.app
#   3. Let's Encrypt auto-generates SSL for both provider domain and subdomain
#
# Example for okmentor.in:
#   okmentor.in CNAME okmentor.rapidslot.in
#   okmentor.rapidslot.in CNAME my-booking-app.ondigitalocean.app
#   Both domains get Let's Encrypt SSL automatically

# Allow ANY custom domain - validated in middleware
ALLOWED_HOSTS.append('*')  # Accept all hosts - we validate in CustomDomainMiddleware

# ============================================================================
# SSL/HTTPS Configuration
# ============================================================================
# Let's Encrypt automatically provisions SSL for all domains when:
# 1. DNS records are properly configured
# 2. Domain resolves to your DigitalOcean app
# 3. HTTPS is enabled in DigitalOcean App Settings


# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django.contrib.humanize',
    'crispy_forms',
    'crispy_bootstrap5',
    # Third-party apps
    'django_celery_beat',
    'mathfilters',
    'cloudinary',
    # Local apps
    'accounts.apps.AccountsConfig',
    'providers.apps.ProvidersConfig',
    'appointments.apps.AppointmentsConfig',
    'subscriptions.apps.SubscriptionsConfig',
    'utils.apps.UtilsConfig',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # Serve static files in production
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    'providers.middleware.SubscriptionCheckMiddleware',
    'providers.middleware.CustomDomainMiddleware',
]

ROOT_URLCONF = 'booking_saas.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'django.template.context_processors.media',
            ],
        },
    },
]

WSGI_APPLICATION = 'booking_saas.wsgi.application'


# Database
# https://docs.djangoproject.com/en/5.0/ref/settings/#databases

# Parse DATABASE_URL for PostgreSQL connection
database_url = os.getenv('DATABASE_URL')

# Always use PostgreSQL if DATABASE_URL is available (both local and production)
if database_url and 'postgresql' in database_url:
    # Parse DATABASE_URL for PostgreSQL configuration
    tmpPostgres = urlparse(database_url)
    
    # Extract database name from path, ensure it's not too long
    db_name = tmpPostgres.path.replace('/', '')
    if len(db_name) > 63:
        # If database name is too long, use a shorter default
        db_name = 'neondb'  # Use Neon's default database name
    
    # Parse query parameters for SSL settings
    query_params = dict(parse_qsl(tmpPostgres.query))
    
    # Neon-specific SSL configuration
    ssl_options = {}
    if 'sslmode' in query_params:
        ssl_options['sslmode'] = query_params['sslmode']
    if 'sslcert' in query_params:
        ssl_options['sslcert'] = query_params['sslcert']
    if 'sslkey' in query_params:
        ssl_options['sslkey'] = query_params['sslkey']
    if 'sslrootcert' in query_params:
        ssl_options['sslrootcert'] = query_params['sslrootcert']
    
    # Add connection retry and timeout settings for better reliability
    ssl_options['connect_timeout'] = 10
    ssl_options['application_name'] = 'booking_saas'
    
    # Neon-specific SNI configuration
    # Extract endpoint ID from hostname (first part before first dot)
    endpoint_id = tmpPostgres.hostname.split('.')[0]
    # Add endpoint to connection options for Neon SNI support
    ssl_options['options'] = f'endpoint={endpoint_id}'
    
    # Test DNS resolution and provide fallback
    host = tmpPostgres.hostname
    
    # Let psycopg2 and the OS natively handle DNS resolution. 
    # Neon serverless databases change IPs behind the AWS load balancer.
    # Hardcoding or caching an IP locally leads to connection timeouts.
    resolved_host = host
    
    # Add connection timeout improvement
    ssl_options['connect_timeout'] = 30  # Increased timeout
    
    # Debug output in development
    if DEBUG:
        print(f"[database-debug] Original DATABASE_URL: {database_url}")
        print(f"[database-debug] Extracted db_name: '{db_name}' (length: {len(db_name)})")
        print(f"[database-debug] Host: {host}")
        print(f"[database-debug] Resolved host: {resolved_host}")
        print(f"[database-debug] Endpoint ID: {endpoint_id}")
        print(f"[database-debug] User: {tmpPostgres.username}")
        print(f"[database-debug] SSL options: {ssl_options}")
    
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.postgresql',
            'NAME': db_name,
            'USER': tmpPostgres.username,
            'PASSWORD': tmpPostgres.password,
            'HOST': resolved_host,  # Use resolved IP or fallback hostname
            'PORT': tmpPostgres.port or 5432,
            'CONN_MAX_AGE': 60,  # Persistent connections for better performance
            'OPTIONS': ssl_options,
            'ATOMIC_REQUESTS': True,  # Atomic requests for better reliability
        }
    }
else:
    # Fallback to SQLite for local development only
    if DEBUG:
        print(f"[database-debug] Using SQLite for local development.")
        print(f"[database-debug] DATABASE_URL environment variable: {database_url}")
    
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': BASE_DIR / 'db.sqlite3',
            'OPTIONS': {
                'timeout': 30,  # 30 second timeout for database locks
                'check_same_thread': False,  # Allow database access from multiple threads
            }
        }
    }


# Password validation
# https://docs.djangoproject.com/en/5.0/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
# https://docs.djangoproject.com/en/5.0/topics/i18n/

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'Asia/Kolkata'  # Indian Standard Time

USE_I18N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.0/howto/static-files/

STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'

# WhiteNoise static files storage
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# Additional locations of static files
STATICFILES_DIRS = [
    BASE_DIR / 'static',
    BASE_DIR / 'subscriptions/static',
]

# Media files (User uploads) - default local path
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

# Use Cloudinary for image hosting when enabled
USE_CLOUDINARY = config('USE_CLOUDINARY', default=True, cast=bool)

if USE_CLOUDINARY:
    # Cloudinary configuration
    CLOUDINARY_CLOUD_NAME = config('CLOUDINARY_CLOUD_NAME')
    CLOUDINARY_API_KEY = config('CLOUDINARY_API_KEY')
    CLOUDINARY_API_SECRET = config('CLOUDINARY_API_SECRET')
    CLOUDINARY_FOLDER = config('CLOUDINARY_FOLDER', default='booking_app')
    
    # Cloudinary transformations for optimization
    CLOUDINARY_TRANSFORMATIONS = {
        'quality': 'auto:good',
        'fetch_format': 'auto',
        'crop': 'limit',
        'width': 2000,
        'height': 2000
    }
    
    # Use Cloudinary storage - Django 5.0+ STORAGES format
    STORAGES = {
        "default": {
            "BACKEND": "utils.cloudinary_storage.CloudinaryMediaStorage",
        },
        "staticfiles": {
            "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
        },
    }
    
    # Also set legacy setting for backward compatibility
    DEFAULT_FILE_STORAGE = 'utils.cloudinary_storage.CloudinaryMediaStorage'
    MEDIA_URL = f'https://res.cloudinary.com/{CLOUDINARY_CLOUD_NAME}/image/auto/'
    
    # Debug output
    if DEBUG:
        print("[storage-debug] Using Cloudinary for media storage")
        print("[storage-debug] CLOUDINARY_CLOUD_NAME:", CLOUDINARY_CLOUD_NAME)
        print("[storage-debug] CLOUDINARY_FOLDER:", CLOUDINARY_FOLDER)
        print("[storage-debug] DEFAULT_FILE_STORAGE:", DEFAULT_FILE_STORAGE)

elif config('USE_DO_SPACES', default=False, cast=bool):
    # Legacy DigitalOcean Spaces support (disabled when using Cloudinary)
    # Map DigitalOcean Spaces credentials
    DO_SPACES_ACCESS_KEY = config('DO_SPACES_ACCESS_KEY')
    DO_SPACES_SECRET_KEY = config('DO_SPACES_SECRET_KEY')
    DO_SPACES_BUCKET_NAME = config('DO_SPACES_BUCKET_NAME')
    DO_SPACES_REGION = config('DO_SPACES_REGION', default='sfo3')
    DO_SPACES_CUSTOM_DOMAIN = config('DO_SPACES_CUSTOM_DOMAIN', default='')
    DO_SPACES_ENDPOINT_URL = config(
        'DO_SPACES_ENDPOINT_URL',
        default=f"https://{DO_SPACES_REGION}.digitaloceanspaces.com",
    )

    # django-storages expects AWS-style names
    AWS_ACCESS_KEY_ID = DO_SPACES_ACCESS_KEY
    AWS_SECRET_ACCESS_KEY = DO_SPACES_SECRET_KEY
    AWS_STORAGE_BUCKET_NAME = DO_SPACES_BUCKET_NAME
    AWS_S3_REGION_NAME = DO_SPACES_REGION
    AWS_S3_ENDPOINT_URL = DO_SPACES_ENDPOINT_URL

    # Determine the domain
    if DO_SPACES_CUSTOM_DOMAIN:
        AWS_S3_CUSTOM_DOMAIN = DO_SPACES_CUSTOM_DOMAIN
    else:
        AWS_S3_CUSTOM_DOMAIN = f"{DO_SPACES_BUCKET_NAME}.{DO_SPACES_REGION}.digitaloceanspaces.com"

    # Storage settings
    AWS_DEFAULT_ACL = 'public-read'  # Set to 'public-read' for public access or None for private
    AWS_QUERYSTRING_AUTH = False  # Don't add auth query params to URLs
    AWS_S3_FILE_OVERWRITE = False  # Don't overwrite files with same name
    AWS_LOCATION = 'media'  # Optional: folder within bucket
    
    # Cache and expiration settings (use callable or remove)
    AWS_S3_OBJECT_PARAMETERS = {
        'CacheControl': 'max-age=86400',
    }

    # Use custom DigitalOcean Spaces storage backend
    STORAGES = {
        "default": {
            "BACKEND": "utils.storage.DigitalOceanSpacesStorage",
        },
        "staticfiles": {
            "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
        },
    }
    
    # Legacy setting for backward compatibility
    DEFAULT_FILE_STORAGE = 'utils.storage.DigitalOceanSpacesStorage'
    MEDIA_URL = f"https://{AWS_S3_CUSTOM_DOMAIN}/"
    
    # If using AWS_LOCATION, append it to MEDIA_URL
    if AWS_LOCATION:
        MEDIA_URL = f"https://{AWS_S3_CUSTOM_DOMAIN}/{AWS_LOCATION}/"
        
    if DEBUG:
        print("[storage-debug] Using DigitalOcean Spaces for media storage")
        print("[storage-debug] DO_SPACES_BUCKET_NAME:", DO_SPACES_BUCKET_NAME)
        print("[storage-debug] DEFAULT_FILE_STORAGE:", DEFAULT_FILE_STORAGE)
else:
    # Fallback to local/database storage
    STORAGES = {
        "default": {
            "BACKEND": "utils.db_storage.DatabaseStorage",
        },
        "staticfiles": {
            "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
        },
    }
    
    # Legacy setting for backward compatibility
    DEFAULT_FILE_STORAGE = 'utils.db_storage.DatabaseStorage'
    
    if DEBUG:
        print("[storage-debug] Using local/database storage")
        print("[storage-debug] DEFAULT_FILE_STORAGE:", DEFAULT_FILE_STORAGE)

# Ensure the media directory exists for local/database storage
os.makedirs(MEDIA_ROOT, exist_ok=True)

# Default primary key field type
# https://docs.djangoproject.com/en/5.0/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Custom User Model
AUTH_USER_MODEL = 'accounts.CustomUser'

# Authentication settings
LOGIN_URL = 'accounts:login'
LOGIN_REDIRECT_URL = 'providers:dashboard'
LOGOUT_REDIRECT_URL = 'accounts:login'

# Email Configuration
EMAIL_BACKEND = config('EMAIL_BACKEND', default='django.core.mail.backends.console.EmailBackend')
EMAIL_HOST = config('EMAIL_HOST', default='smtp.gmail.com')
EMAIL_PORT = config('EMAIL_PORT', default=587, cast=int)
EMAIL_USE_TLS = config('EMAIL_USE_TLS', default=True, cast=bool)
EMAIL_HOST_USER = config('EMAIL_HOST_USER', default='')
EMAIL_HOST_PASSWORD = config('EMAIL_HOST_PASSWORD', default='')
DEFAULT_FROM_EMAIL = config('DEFAULT_FROM_EMAIL', default='noreply@rapidslot.in')

# Celery Configuration
CELERY_BROKER_URL = config('CELERY_BROKER_URL', default='redis://localhost:6379/0')
CELERY_RESULT_BACKEND = config('CELERY_RESULT_BACKEND', default='redis://localhost:6379/0')
CELERY_ACCEPT_CONTENT = ['json']
CELERY_TASK_SERIALIZER = 'json'
CELERY_RESULT_SERIALIZER = 'json'
CELERY_TIMEZONE = TIME_ZONE

# SSL Configuration for custom domains
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
SECURE_SSL_REDIRECT = not DEBUG  # Redirect all non-HTTPS requests to HTTPS in production

# ============================================================================
# Let's Encrypt SSL Configuration
# ============================================================================
# DigitalOcean App Platform automatically manages Let's Encrypt certificates for:
# 1. All domains listed in your DigitalOcean App Settings
# 2. All provider custom domains (once DNS is verified)
#
# How it works:
# 1. Provider adds CNAME record in their registrar
#    Example: okmentor.in CNAME okmentor.rapidslot.in
# 2. okmentor.rapidslot.in resolves to your DigitalOcean app
# 3. DigitalOcean/Let's Encrypt verifies domain ownership
# 4. SSL certificate is automatically generated (90-day expiry)
# 5. Certificate auto-renews 30 days before expiry
#
# To add a new provider domain to SSL:
# 1. Provider completes DNS setup (adds CNAME record)
# 2. Visit domain in browser (wait for DNS propagation ~5-48 hours)
# 3. DigitalOcean detects new domain and provisions SSL
# 4. No manual SSL setup needed!

# ACME Challenge for Let's Encrypt verification (DigitalOcean managed)
# No configuration needed - DigitalOcean handles ACME challenge automatically
ACME_WELL_KNOWN_URL = '/.well-known/acme-challenge/'

# Custom domain SSL status tracking
CUSTOM_DOMAIN_SSL_CHECK_INTERVAL = 3600  # Check SSL status every hour (seconds)
CUSTOM_DOMAIN_VERIFICATION_TIMEOUT = 86400  # 24 hours to verify domain before SSL

# Server email (for error notifications)
SERVER_EMAIL = DEFAULT_FROM_EMAIL

# Custom domain settings
CUSTOM_DOMAIN_VERIFICATION_TIMEOUT = 86400  # 24 hours in seconds

# Logging configuration for domain verification
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
        'file': {
            'level': 'DEBUG',
            'class': 'logging.FileHandler',
            'filename': 'domain_verification.log',
        },
    },
    'loggers': {
        'providers.domain_utils': {
            'handlers': ['console', 'file'],
            'level': 'DEBUG',
            'propagate': True,
        },
    },
}

CELERY_BEAT_SCHEDULER = 'django_celery_beat.schedulers:DatabaseScheduler'

if DEBUG:
    # Storage debug output is now handled in the storage configuration above
    pass

# Razorpay Configuration
RAZORPAY_KEY_ID = config('RAZORPAY_KEY_ID', default='')
RAZORPAY_KEY_SECRET = config('RAZORPAY_KEY_SECRET', default='')
RAZORPAY_WEBHOOK_SECRET = config('RAZORPAY_WEBHOOK_SECRET', default='')

# Site Configuration
SITE_NAME = config('SITE_NAME', default='BookingSaaS')
SITE_URL = config('SITE_URL', default='http://localhost:8000')

# Subscription Plans Configuration
FREE_PLAN_APPOINTMENT_LIMIT = 5
FREE_PLAN_SERVICE_LIMIT = 3
PRO_PLAN_PRICE = 5  # in INR
TRIAL_PERIOD_DAYS = 14
GRACE_PERIOD_DAYS = 3

# Session Configuration
SESSION_COOKIE_AGE = 1209600  # 2 weeks
SESSION_SAVE_EVERY_REQUEST = False

# Twilio SMS Configuration (PRO Plan Only)
TWILIO_ACCOUNT_SID = config('TWILIO_ACCOUNT_SID', default='')
TWILIO_AUTH_TOKEN = config('TWILIO_AUTH_TOKEN', default='')
TWILIO_PHONE_NUMBER = config('TWILIO_PHONE_NUMBER', default='')

# Email Tracking
EMAIL_TRACK_DELIVERY = True

# Notification Settings
SEND_WELCOME_EMAIL = True
SEND_APPOINTMENT_CONFIRMATION = True
SEND_APPOINTMENT_REMINDER = True
REMINDER_HOURS_BEFORE = 24

# Google Calendar API (PRO plan only)
GOOGLE_CLIENT_ID = config('GOOGLE_CLIENT_ID', default='')
GOOGLE_CLIENT_SECRET = config('GOOGLE_CLIENT_SECRET', default='')

# OpenAI API (AI Features)
OPENAI_API_KEY = config('OPENAI_API_KEY', default='')

# CSRF Trusted Origins (Required for all platforms)
CSRF_TRUSTED_ORIGINS = [
    'https://stingray-app-4kct6.ondigitalocean.app',
    'https://*.railway.app',
    'https://*.koyeb.app',
    'https://rapidslot.in',
    'https://www.rapidslot.in',
    'http://localhost:8000',
    'http://127.0.0.1:8000',
]

# Add Koyeb domain to CSRF trusted origins if available
if KOYEB_APP_DOMAIN:
    CSRF_TRUSTED_ORIGINS.append(f'https://{KOYEB_APP_DOMAIN}')

# CSRF debugging for development
if DEBUG:
    import logging
    csrf_logger = logging.getLogger('django.csrf')
    csrf_logger.setLevel(logging.DEBUG)
    
    # Allow all origins in development for testing
    CSRF_COOKIE_SECURE = False
    SESSION_COOKIE_SECURE = False
    # Ensure CSRF cookie is accessible
    CSRF_COOKIE_HTTPONLY = False
    
    # Custom CSRF failure handler for debugging
    def csrf_failure(request, reason=""):
        from django.http import HttpResponseForbidden
        print(f"[CSRF_DEBUG] CSRF Failure: {reason}")
        print(f"[CSRF_DEBUG] Request method: {request.method}")
        print(f"[CSRF_DEBUG] Request headers: {dict(request.headers)}")
        print(f"[CSRF_DEBUG] Session key: {request.session.session_key}")
        print(f"[CSRF_DEBUG] CSRF cookie: {request.COOKIES.get('csrftoken', 'NOT FOUND')}")
        return HttpResponseForbidden(f"CSRF verification failed. Reason: {reason}")
    
    CSRF_FAILURE_VIEW = 'booking_saas.settings.csrf_failure'

# Platform detection
if os.environ.get('KOYEB_ENVIRONMENT'):
    # Koyeb-specific settings
    ALLOWED_HOSTS = ['*']
    DEBUG = False
    SECURE_SSL_REDIRECT = True
    SECURE_HSTS_SECONDS = 31536000
    SECURE_HSTS_INCLUDE_SUBDOMAINS = True
    SECURE_HSTS_PRELOAD = True

# Allow all hosts in Railway (Railway handles this via proxy)
if os.environ.get('RAILWAY_ENVIRONMENT'):
    ALLOWED_HOSTS = ['*']
    DEBUG = False
