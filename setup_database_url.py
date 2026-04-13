#!/usr/bin/env python3
"""
Database URL Setup Helper
This script helps you set up the DATABASE_URL environment variable for different platforms
"""

import os
import sys

def show_database_help():
    """Show database setup instructions for different platforms"""
    
    print("🗄️  Database URL Setup Help")
    print("=" * 50)
    print()
    
    print("📋 Current Environment Variables:")
    database_url = os.getenv('DATABASE_URL')
    if database_url:
        print(f"DATABASE_URL: {database_url}")
    else:
        print("DATABASE_URL: Not set ❌")
    print()
    
    print("🚀 Platform-Specific Instructions:")
    print()
    
    print("1️⃣  KOYEB:")
    print("   - Add a PostgreSQL service to your Koyeb app")
    print("   - Koyeb automatically sets DATABASE_URL")
    print("   - Format: postgresql://user:pass@host:port/dbname")
    print()
    
    print("2️⃣  NEON (External):")
    print("   - Get connection string from Neon dashboard")
    print("   - Set DATABASE_URL in Koyeb environment variables")
    print("   - Example: postgresql://neondb_owner:npg_xxx@ep-xxx.us-east-1.aws.neon.tech/neondb")
    print()
    
    print("3️⃣  RAILWAY:")
    print("   - Add PostgreSQL service in Railway")
    print("   - Railway automatically sets DATABASE_URL")
    print("   - Reference the service in your app")
    print()
    
    print("4️⃣  LOCAL DEVELOPMENT:")
    print("   - Leave DATABASE_URL unset to use SQLite")
    print("   - Or set to local PostgreSQL if you have one")
    print()
    
    print("🔧 Environment Variable Setup:")
    print("   In Koyeb Dashboard > Service > Environment Variables:")
    print("   Key: DATABASE_URL")
    print("   Value: postgresql://user:password@host:port/database")
    print()
    
    print("🐛 Troubleshooting:")
    print("   - Check that DATABASE_URL starts with 'postgresql://'")
    print("   - Verify database name is <= 63 characters")
    print("   - Ensure credentials are correct")
    print("   - Check network connectivity to database host")

def validate_database_url(url):
    """Validate a database URL format"""
    if not url:
        return False, "No URL provided"
    
    if not url.startswith('postgresql://'):
        return False, "URL must start with 'postgresql://'"
    
    try:
        from urllib.parse import urlparse
        parsed = urlparse(url)
        
        if not parsed.hostname:
            return False, "Missing hostname"
        
        if not parsed.username:
            return False, "Missing username"
        
        db_name = parsed.path.replace('/', '')
        if len(db_name) > 63:
            return False, f"Database name too long: {len(db_name)} > 63 characters"
        
        return True, "Valid URL"
    except Exception as e:
        return False, f"Parse error: {e}"

if __name__ == "__main__":
    if len(sys.argv) > 1:
        # Validate a provided URL
        url = sys.argv[1]
        is_valid, message = validate_database_url(url)
        if is_valid:
            print(f"✅ {message}")
        else:
            print(f"❌ {message}")
    else:
        # Show help
        show_database_help()
