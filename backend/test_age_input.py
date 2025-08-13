#!/usr/bin/env python3

import sys
import os
sys.path.append('/home/akino/Documents/react_starter/backend')

from app.models.campaigns import CampaignCreate
import json

# Test data with min_age and max_age fields
print("Testing min_age and max_age input validation...\n")

# Test 1: Valid age range
test_data_1 = {
    "brand_name": "Test Brand",
    "campaign_objective": "Brand Awareness",
    "industry_product_category": "Technology",
    "location_geo_details": "US",
    "total_budget": 10000.0,
    "campaign_duration_days": 30,
    "min_age": 18,
    "max_age": 35,
    "target_audience_gender": ["male", "female"],
    "platforms": ["facebook", "instagram"],
    "brand_tone_voice": "professional"
}

try:
    campaign1 = CampaignCreate(**test_data_1)
    print("Test 1 - Valid age range accepted:")
    print(f"   Min age: {campaign1.min_age}")
    print(f"   Max age: {campaign1.max_age}")
    print(f"   Age range covers: {campaign1.max_age - campaign1.min_age + 1} years")
except Exception as e:
    print(f"Test 1 failed: {e}")

print()

# Test 2: Different valid age range
test_data_2 = {
    "brand_name": "Test Brand 2", 
    "campaign_objective": "Lead Generation",
    "industry_product_category": "Healthcare",
    "location_geo_details": "Canada",
    "total_budget": 15000.0,
    "campaign_duration_days": 45,
    "min_age": 25,
    "max_age": 55,
    "target_audience_gender": ["female"],
    "platforms": ["linkedin", "twitter"],
    "brand_tone_voice": "friendly"
}

try:
    campaign2 = CampaignCreate(**test_data_2)
    print("Test 2 - Different age range accepted:")
    print(f"   Min age: {campaign2.min_age}")
    print(f"   Max age: {campaign2.max_age}")
    print(f"   Age range covers: {campaign2.max_age - campaign2.min_age + 1} years")
except Exception as e:
    print(f"Test 2 failed: {e}")

print()

# Test 3: Invalid - max_age less than min_age
test_data_3 = {
    "brand_name": "Test Brand 3",
    "campaign_objective": "Sales",
    "industry_product_category": "Retail",
    "location_geo_details": "UK",
    "total_budget": 8000.0,
    "campaign_duration_days": 20,
    "min_age": 35,
    "max_age": 25,  # Invalid: less than min_age
    "target_audience_gender": ["male"],
    "platforms": ["tiktok"],
    "brand_tone_voice": "casual"
}

try:
    campaign3 = CampaignCreate(**test_data_3)
    print("Test 3 - This should not pass")
except Exception as e:
    print(f"Test 3 - Correctly rejected invalid age range: {e}")

print()

# Test 4: Invalid age values (too young)
test_data_4 = {
    "brand_name": "Test Brand 4",
    "campaign_objective": "Brand Awareness",
    "industry_product_category": "Technology",
    "location_geo_details": "US",
    "total_budget": 10000.0,
    "campaign_duration_days": 30,
    "min_age": 10,  # Too young (below 13)
    "max_age": 18,
    "target_audience_gender": ["male", "female"],
    "platforms": ["facebook"],
    "brand_tone_voice": "professional"
}

try:
    campaign4 = CampaignCreate(**test_data_4)
    print("Test 4 - This should not pass")
except Exception as e:
    print(f"Test 4 - Correctly rejected age below minimum: {e}")

print()

# Test 5: Edge case - equal min and max age
test_data_5 = {
    "brand_name": "Test Brand 5",
    "campaign_objective": "Targeted Campaign",
    "industry_product_category": "Education",
    "location_geo_details": "Australia",
    "total_budget": 5000.0,
    "campaign_duration_days": 15,
    "min_age": 25,
    "max_age": 25,  # Equal to min_age
    "target_audience_gender": ["female"],
    "platforms": ["instagram"],
    "brand_tone_voice": "educational"
}

try:
    campaign5 = CampaignCreate(**test_data_5)
    print("Test 5 - This should not pass (equal ages)")
except Exception as e:
    print(f"Test 5 - Correctly rejected equal min/max ages: {e}")

print()

# Example JSON payload for API testing
example_payload = {
    "brand_name": "Example Brand",
    "campaign_objective": "Brand Awareness", 
    "industry_product_category": "Technology",
    "location_geo_details": "United States",
    "total_budget": 50000.0,
    "campaign_duration_days": 60,
    "min_age": 18,
    "max_age": 45,
    "target_audience_gender": ["male", "female"],
    "platforms": ["facebook", "instagram", "twitter"],
    "brand_tone_voice": "professional and engaging"
}

print("Example JSON payload for your API:")
print(json.dumps(example_payload, indent=2))
print("\nAll tests completed!")
