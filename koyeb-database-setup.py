#!/usr/bin/env python3
"""
Koyeb Database Setup Script
This script helps set up PostgreSQL database for Koyeb deployment
"""

import os
import sys
import django
from django.core.management import execute_from_command_line

def setup_database():
    """Setup database for Koyeb deployment"""
    
    # Set up Django
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'booking_saas.settings')
    django.setup()
    
    print("🚀 Setting up database for Koyeb deployment...")
    
    # Run migrations
    try:
        print("📊 Running database migrations...")
        execute_from_command_line(['manage.py', 'migrate', '--no-input'])
        print("✅ Migrations completed successfully")
    except Exception as e:
        print(f"❌ Migration failed: {e}")
        return False
    
    # Create superuser (optional)
    if os.environ.get('CREATE_SUPERUSER', '').lower() == 'true':
        try:
            print("👤 Creating superuser...")
            from django.contrib.auth import get_user_model
            User = get_user_model()
            
            username = os.environ.get('SUPERUSER_USERNAME', 'admin')
            email = os.environ.get('SUPERUSER_EMAIL', 'admin@rapidslot.in')
            password = os.environ.get('SUPERUSER_PASSWORD', 'admin123')
            
            if not User.objects.filter(username=username).exists():
                User.objects.create_superuser(username, email, password)
                print(f"✅ Superuser '{username}' created successfully")
            else:
                print(f"ℹ️  Superuser '{username}' already exists")
        except Exception as e:
            print(f"❌ Superuser creation failed: {e}")
    
    # Collect static files
    try:
        print("📁 Collecting static files...")
        execute_from_command_line(['manage.py', 'collectstatic', '--noinput'])
        print("✅ Static files collected successfully")
    except Exception as e:
        print(f"❌ Static file collection failed: {e}")
        return False
    
    print("🎉 Database setup completed successfully!")
    return True

if __name__ == '__main__':
    success = setup_database()
    sys.exit(0 if success else 1)
