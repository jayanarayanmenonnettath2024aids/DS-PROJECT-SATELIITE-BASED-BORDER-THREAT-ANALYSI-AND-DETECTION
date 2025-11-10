#!/usr/bin/env python3
"""
Test Sentinel Hub OAuth2 credentials
"""

import os
from dotenv import load_dotenv

# Load credentials
load_dotenv()

print("=" * 60)
print("🔍 SENTINEL HUB OAUTH2 VERIFICATION")
print("=" * 60)
print()

client_id = os.getenv("SENTINEL_CLIENT_ID")
client_secret = os.getenv("SENTINEL_CLIENT_SECRET")

print(f"Client ID: {client_id}")
print(f"Client Secret: {'*' * 20 if client_secret else 'Not set'}")
print()

if not client_id or not client_secret:
    print("❌ Credentials not found!")
    exit(1)

print("� Testing OAuth2 authentication...")
print()

try:
    from sentinelhub import SHConfig
    
    # Configure Sentinel Hub
    config = SHConfig()
    config.sh_client_id = client_id
    config.sh_client_secret = client_secret
    config.sh_base_url = 'https://sh.dataspace.copernicus.eu'
    config.sh_token_url = 'https://identity.dataspace.copernicus.eu/auth/realms/CDSE/protocol/openid-connect/token'
    
    # Try to get a token
    from sentinelhub import SentinelHubSession
    
    session = SentinelHubSession(config=config)
    token = session.token
    
    if token:
        print("✅ SUCCESS! OAuth2 authentication working!")
        print(f"   Token obtained: {token['access_token'][:20]}...")
        print()
        print("✅ Your Sentinel Hub credentials are VALID!")
        print()
        print("🎯 You can now use Real-Time satellite mode in the dashboard!")
        print("   The system will download actual Sentinel-2 imagery from space!")
        
    else:
        print("❌ Could not obtain token")
        
except ImportError:
    print("❌ sentinelhub library not installed")
    print("   Run: pip install sentinelhub")
except Exception as e:
    print(f"❌ Authentication failed: {e}")
    print()
    print("⚠️  Please verify:")
    print("   1. Client ID and Secret are correct")
    print("   2. OAuth client is active at https://shapps.dataspace.copernicus.eu/dashboard")

print()
print("=" * 60)
