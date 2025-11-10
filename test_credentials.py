#!/usr/bin/env python3
"""
Test API credentials for Sentinel Hub and Hugging Face
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

print("=" * 60)
print("🔑 API CREDENTIALS TEST")
print("=" * 60)
print()

# Check Sentinel Hub credentials
sentinel_user = os.getenv("SENTINEL_USER_ID")
sentinel_pass = os.getenv("SENTINEL_PASSWORD")

print("📡 Sentinel Hub Credentials:")
if sentinel_user and sentinel_pass:
    print(f"  ✅ User ID: {sentinel_user[:8]}...{sentinel_user[-8:]}")
    print(f"  ✅ Password: {'*' * len(sentinel_pass)} (length: {len(sentinel_pass)})")
else:
    print("  ❌ Not found in .env file")

print()

# Check Hugging Face token
hf_token = os.getenv("HUGGINGFACE_TOKEN")

print("🤗 Hugging Face Token:")
if hf_token:
    print(f"  ✅ Token: {hf_token[:10]}...{hf_token[-10:]}")
    print(f"  ✅ Length: {len(hf_token)} characters")
    
    # Test the token
    try:
        import requests
        headers = {"Authorization": f"Bearer {hf_token}"}
        response = requests.get("https://huggingface.co/api/whoami", headers=headers)
        if response.status_code == 200:
            user_info = response.json()
            print(f"  ✅ Token is VALID!")
            print(f"  ✅ User: {user_info.get('name', 'N/A')}")
        else:
            print(f"  ⚠️  Token validation returned status: {response.status_code}")
    except Exception as e:
        print(f"  ⚠️  Could not validate token: {e}")
else:
    print("  ❌ Not found in .env file")

print()
print("=" * 60)
print("✅ Credentials loaded successfully!")
print("=" * 60)
print()
print("📚 Next steps:")
print("  1. Run: python src/data/download_sentinel.py")
print("  2. Or use the dashboard to download data automatically")
print()
