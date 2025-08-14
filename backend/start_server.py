#!/usr/bin/env python3

import sys
import os
sys.path.append('/home/akino/Documents/react_starter/backend')

import uvicorn
from app.main import app

if __name__ == "__main__":
    print("🚀 Starting FastAPI server...")
    print("📡 Server will be available at: http://localhost:8000")
    print("📖 API docs available at: http://localhost:8000/docs")
    print("🔄 Auto-reload enabled for development")
    print()
    
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        reload_dirs=["/home/akino/Documents/react_starter/backend"]
    )
