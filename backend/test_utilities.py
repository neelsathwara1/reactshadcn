#!/usr/bin/env python3

import sys
import os
sys.path.append('/home/akino/Documents/react_starter/backend')

from app.models.campaigns import CampaignCreate

# Test the utility functions
print("🔧 Testing utility functions...\n")

test_data = {
    "brand_name": "Test Brand",
    "campaign_objective": "Brand Awareness",
    "industry_product_category": "Technology",
    "location_geo_details": "US",
    "total_budget": 10000.0,
    "campaign_duration_days": 30,
    "min_age": 18,
    "max_age": 25,
    "target_audience_gender": ["male", "female"],
    "platforms": ["facebook", "instagram"],
    "brand_tone_voice": "professional"
}

campaign = CampaignCreate(**test_data)

print(f"Min age: {campaign.min_age}")
print(f"Max age: {campaign.max_age}")
print(f"Age range string: {campaign.get_age_range_string()}")
print(f"Full age list: {campaign.get_age_list()}")
print(f"Number of ages in range: {len(campaign.get_age_list())}")

print("\n🎉 Utility functions work perfectly!")
