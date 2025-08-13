# app/routes/campaigns.py
from fastapi import APIRouter, Depends, Header
from datetime import datetime
from bson import ObjectId
from app.models.campaigns import CampaignCreate
from app.tenants import get_tenant_db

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
