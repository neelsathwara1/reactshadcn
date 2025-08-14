#uvicorn app.main:app --reload
# app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import campaigns

app = FastAPI(title="Multi-tenant Campaign API")

# Add CORS middleware to allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for debugging
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add a simple test endpoint
@app.get("/test")
def test_endpoint():
    return {"message": "API is working!", "status": "success"}

app.include_router(campaigns.router)