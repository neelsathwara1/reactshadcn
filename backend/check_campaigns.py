#!/usr/bin/env python3

import sys
import os
sys.path.append('/home/akino/Documents/react_starter/backend')

from app.tenants import get_tenant_db

# Check if our test campaign was saved
print("🔍 Checking MongoDB for saved campaigns...")

try:
    db = get_tenant_db("test_tenant")
    campaigns = list(db.campaigns.find())
    
    print(f"📊 Found {len(campaigns)} campaigns in test_tenant database:")
    print()
    
    for i, campaign in enumerate(campaigns, 1):
        print(f"Campaign {i}:")
        print(f"  📝 Brand: {campaign.get('brand_name', 'N/A')}")
        print(f"  🎯 Objective: {campaign.get('campaign_objective', 'N/A')}")
        print(f"  💰 Budget: ${campaign.get('total_budget', 'N/A')}")
        print(f"  👥 Age Range: {campaign.get('min_age', 'N/A')}-{campaign.get('max_age', 'N/A')}")
        print(f"  📅 Created: {campaign.get('created_at', 'N/A')}")
        print(f"  🆔 ID: {campaign.get('_id', 'N/A')}")
        print()

except Exception as e:
    print(f"❌ Error checking MongoDB: {e}")
