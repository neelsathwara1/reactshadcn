# app/routes/campaigns.py
from fastapi import APIRouter, Depends, Header
from datetime import datetime
from bson import ObjectId
from app.models.campaigns import CampaignCreate
from app.tenants import get_tenant_db
from typing import List

router = APIRouter()

@router.post("/campaigns")
def create_campaign(
    payload: CampaignCreate,
    x_tenant_id: str = Header(...)
):
    db = get_tenant_db(x_tenant_id)
    # Use model_dump() instead of dict() for Pydantic v2
    new_campaign = payload.model_dump()
    new_campaign["_id"] = str(ObjectId())
    new_campaign["created_at"] = datetime.utcnow()
    new_campaign["status"] = "active"
    db.campaigns.insert_one(new_campaign)
    return {"message": "Campaign created", "id": new_campaign["_id"]}

@router.get("/campaigns")
def get_campaigns(x_tenant_id: str = Header(...)):
    """Get all campaigns for a tenant."""
    db = get_tenant_db(x_tenant_id)
    campaigns = list(db.campaigns.find())
    
    # Convert ObjectId to string for JSON serialization
    for campaign in campaigns:
        if "_id" in campaign:
            campaign["_id"] = str(campaign["_id"])
    
    return {
        "campaigns": campaigns,
        "total": len(campaigns)
    }

@router.get("/campaigns/{campaign_id}")
def get_campaign(campaign_id: str, x_tenant_id: str = Header(...)):
    """Get a specific campaign by ID."""
    db = get_tenant_db(x_tenant_id)
    campaign = db.campaigns.find_one({"_id": campaign_id})
    
    if not campaign:
        return {"error": "Campaign not found"}, 404
    
    # Convert ObjectId to string
    campaign["_id"] = str(campaign["_id"])
    return campaign
