#!/usr/bin/env python3
"""
Test script for GrowCycle authentication system
"""

import requests
import json

# API base URL
BASE_URL = "http://localhost:8000"

def test_health_check():
    """Test the health check endpoint"""
    print("🔍 Testing health check...")
    try:
        response = requests.get(f"{BASE_URL}/")
        print(f"✅ Health check: {response.status_code}")
        print(f"📄 Response: {response.json()}")
        return True
    except Exception as e:
        print(f"❌ Health check failed: {e}")
        return False

def test_register():
    """Test user registration"""
    print("\n🔍 Testing user registration...")
    user_data = {
        "email": "test@growcycle.com",
        "username": "testuser",
        "full_name": "Test User",
        "password": "testpass123"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/api/auth/register", json=user_data)
        print(f"✅ Registration: {response.status_code}")
        if response.status_code == 200:
            print(f"📄 Response: {response.json()}")
        else:
            print(f"❌ Error: {response.text}")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ Registration failed: {e}")
        return False

def test_login():
    """Test user login"""
    print("\n🔍 Testing user login...")
    login_data = {
        "email": "demo@growcycle.com",
        "password": "demo123"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/api/auth/login", json=login_data)
        print(f"✅ Login: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"📄 Token: {data['access_token'][:50]}...")
            return data['access_token']
        else:
            print(f"❌ Error: {response.text}")
            return None
    except Exception as e:
        print(f"❌ Login failed: {e}")
        return None

def test_get_user_info(token):
    """Test getting user information"""
    print("\n🔍 Testing get user info...")
    headers = {"Authorization": f"Bearer {token}"}
    
    try:
        response = requests.get(f"{BASE_URL}/api/auth/me", headers=headers)
        print(f"✅ Get user info: {response.status_code}")
        if response.status_code == 200:
            print(f"📄 User: {response.json()}")
        else:
            print(f"❌ Error: {response.text}")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ Get user info failed: {e}")
        return False

def test_systems_endpoint():
    """Test systems endpoint"""
    print("\n🔍 Testing systems endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/api/systems/")
        print(f"✅ Systems: {response.status_code}")
        print(f"📄 Response: {response.json()}")
        return True
    except Exception as e:
        print(f"❌ Systems endpoint failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 Starting GrowCycle API Tests...")
    print("=" * 50)
    
    # Test health check
    if not test_health_check():
        print("❌ Health check failed. Is the server running?")
        return
    
    # Test registration
    test_register()
    
    # Test login
    token = test_login()
    if token:
        # Test get user info
        test_get_user_info(token)
    
    # Test other endpoints
    test_systems_endpoint()
    
    print("\n" + "=" * 50)
    print("🎉 Tests completed!")
    print("\n📝 Next steps:")
    print("   1. Start the frontend development")
    print("   2. Test the full application")
    print("   3. Add more API endpoints")

if __name__ == "__main__":
    main() 