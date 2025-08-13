# app/models/campaigns.py
from pydantic import BaseModel, Field, validator
from typing import List, Optional, Union
from datetime import datetime

class CampaignCreate(BaseModel):
    brand_name: str
    campaign_objective: str
    industry_product_category: str
    location_geo_details: str
    total_budget: float
    campaign_duration_days: int
    min_age: int
    max_age: int
    target_audience_gender: List[str]
    platforms: List[str]
    brand_tone_voice: str
    
    @validator('min_age')
    def validate_min_age(cls, v):
        """Validate minimum age."""
        if not (13 <= v <= 120):
            raise ValueError("Minimum age must be between 13 and 120")
        return v
    
    @validator('max_age')
    def validate_max_age(cls, v, values):
        """Validate maximum age and ensure it's greater than min_age."""
        if not (13 <= v <= 120):
            raise ValueError("Maximum age must be between 13 and 120")
        
        # Check if min_age exists and max_age is greater
        if 'min_age' in values and v <= values['min_age']:
            raise ValueError("Maximum age must be greater than minimum age")
        
        return v
    
    def get_age_list(self) -> List[int]:
        """Generate a list of all ages in the range (inclusive)."""
        return list(range(self.min_age, self.max_age + 1))
    
    def get_age_range_string(self) -> str:
        """Get a human-readable age range string."""
        return f"{self.min_age}-{self.max_age}"

class CampaignDB(CampaignCreate):
    id: str = Field(..., alias="_id")
    created_at: datetime
    status: str
