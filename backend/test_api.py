#!/usr/bin/env python3

import requests
import json

# Test data that matches our form
test_campaign = {
    "brand_name": "Test Brand API",
    "campaign_objective": "BRAND_AWARENESS",
    "industry_product_category": "Technology",
    "location_geo_details": "United States",
    "total_budget": 50000.0,
    "campaign_duration_days": 30,
    "min_age": 18,
    "max_age": 45,
    "target_audience_gender": ["male", "female"],
    "platforms": ["facebook", "instagram"],
    "brand_tone_voice": "Professional and engaging"
}

print("🧪 Testing API endpoint...")
print(f"📤 Sending POST request to: http://localhost:8001/campaigns")
print(f"📦 Data: {json.dumps(test_campaign, indent=2)}")
print()

try:
    response = requests.post(
        "http://localhost:8001/campaigns",
        headers={
            "Content-Type": "application/json",
            "X-Tenant-ID": "test_tenant"
        },
        json=test_campaign
    )
    
    print(f"📊 Response Status: {response.status_code}")
    print(f"📋 Response Headers: {dict(response.headers)}")
    print(f"📄 Response Body: {response.text}")
    
    if response.status_code == 200:
        print("✅ API test successful!")
        result = response.json()
        print(f"🎉 Campaign created with ID: {result.get('id')}")
    else:
        print("❌ API test failed!")
        
except requests.exceptions.ConnectionError:
    print("❌ Could not connect to the API. Make sure the server is running on port 8001.")
except Exception as e:
    print(f"❌ Error: {e}")
