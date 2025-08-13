#uvicorn app.main:app --reload
# app/main.py
from fastapi import FastAPI
from app.routes import campaigns

app = FastAPI(title="Multi-tenant Campaign API")

app.include_router(campaigns.router)