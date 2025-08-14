#!/usr/bin/env python3

import requests
import json

# Test the exact same request the frontend would make
test_data = {
    "brand_name": "Frontend Test",
    "campaign_objective": "BRAND_AWARENESS",
    "industry_product_category": "Technology",
    "location_geo_details": "United States",
    "total_budget": 25000.0,
    "campaign_duration_days": 30,
    "min_age": 25,
    "max_age": 45,
    "target_audience_gender": ["male", "female"],
    "platforms": ["facebook", "instagram"],
    "brand_tone_voice": "Professional"
}

print("🧪 Testing frontend connection...")
print("📡 Trying to connect to: http://localhost:8001/campaigns")

try:
    response = requests.post(
        "http://localhost:8001/campaigns",
        headers={
            "Content-Type": "application/json",
            "X-Tenant-ID": "default_tenant"
        },
        json=test_data,
        timeout=10
    )
    
    print(f"✅ Response Status: {response.status_code}")
    print(f"📄 Response: {response.text}")
    
    if response.status_code == 200:
        print("🎉 API is working! The issue might be with browser CORS.")
    
except requests.exceptions.ConnectionError as e:
    print(f"❌ Connection Error: {e}")
    print("🔍 This suggests the server is not running on port 8001")
    
except requests.exceptions.Timeout as e:
    print(f"❌ Timeout Error: {e}")
    
except Exception as e:
    print(f"❌ Other Error: {e}")

# Also test if we can reach the server on a different address
print("\n🔍 Testing alternative addresses...")

alternatives = [
    "http://127.0.0.1:8001/campaigns",
    "http://0.0.0.0:8001/campaigns"
]

for url in alternatives:
    try:
        response = requests.get(f"{url.replace('/campaigns', '')}/campaigns", 
                              headers={"X-Tenant-ID": "default_tenant"}, 
                              timeout=5)
        print(f"✅ {url} - Working (Status: {response.status_code})")
    except Exception as e:
        print(f"❌ {url} - Failed: {e}")
