#!/usr/bin/env python3

import requests
import json

print("🧪 Testing GET campaigns endpoint...")

try:
    response = requests.get(
        "http://localhost:8001/campaigns",
        headers={"X-Tenant-ID": "test_tenant"}
    )
    
    print(f"📊 Response Status: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Found {data['total']} campaigns:")
        
        for i, campaign in enumerate(data['campaigns'], 1):
            print(f"\nCampaign {i}:")
            print(f"  📝 Brand: {campaign.get('brand_name')}")
            print(f"  🎯 Objective: {campaign.get('campaign_objective')}")
            print(f"  💰 Budget: ${campaign.get('total_budget')}")
            print(f"  👥 Age: {campaign.get('min_age')}-{campaign.get('max_age')}")
            print(f"  🆔 ID: {campaign.get('_id')}")
    else:
        print(f"❌ Error: {response.text}")
        
except Exception as e:
    print(f"❌ Error: {e}")
