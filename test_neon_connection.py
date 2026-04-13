#!/usr/bin/env python3
"""
Test Neon PostgreSQL Connection
Simple script to verify database connection status
"""

import os
import django
from django.conf import settings

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'booking_saas.settings')
django.setup()

print("🔍 Neon PostgreSQL Connection Test")
print("=" * 50)

# Check database configuration
db_config = settings.DATABASES['default']
print(f"📊 Database Engine: {db_config['ENGINE']}")
print(f"🏷️  Database Name: {db_config['NAME']}")
print(f"🌐 Database Host: {db_config['HOST']}")
print(f"👤 Database User: {db_config['USER']}")
print(f"🔌 Port: {db_config['PORT']}")

# Check if it's PostgreSQL
is_postgresql = 'postgresql' in db_config['ENGINE']
print(f"✅ Using PostgreSQL: {is_postgresql}")

# Check environment variables
database_url = os.getenv('DATABASE_URL')
print(f"🔗 DATABASE_URL: {'Set' if database_url else 'Not Set'}")

if database_url:
    print(f"📝 URL Length: {len(database_url)} characters")
    if 'neon' in database_url.lower():
        print("🌟 Neon Database Detected: YES")
    else:
        print("🌟 Neon Database Detected: NO")

# Test actual connection
print("\n🧪 Testing Database Connection...")
try:
    from django.db import connection
    with connection.cursor() as cursor:
        cursor.execute("SELECT 1 as test")
        result = cursor.fetchone()
        print(f"✅ Connection SUCCESS: {result}")
        print("🎉 Neon PostgreSQL is working!")
        
        # Check if table exists
        cursor.execute("""
            SELECT EXISTS (
                SELECT FROM information_schema.tables 
                WHERE table_name = 'providers_serviceprovider'
            );
        """)
        table_exists = cursor.fetchone()[0]
        print(f"📋 providers_serviceprovider table exists: {table_exists}")
        
        if table_exists:
            cursor.execute("SELECT COUNT(*) FROM providers_serviceprovider")
            count = cursor.fetchone()[0]
            print(f"👥 Total providers in database: {count}")
        
except Exception as e:
    print(f"❌ Connection FAILED: {e}")
    print("💡 Check your DATABASE_URL configuration")

print("\n" + "=" * 50)
print("🏁 Test Complete!")
