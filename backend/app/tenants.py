# app/tenants.py
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")

# Initialize MongoDB client with connection validation
def initialize_mongodb_client():
    """Initialize and validate MongoDB connection."""
    try:
        client = MongoClient(MONGO_URI)
        # Test the connection
        client.admin.command('ping')
        print(f"Successfully connected to MongoDB")
        return client
    except ConnectionFailure as e:
        print(f"Failed to connect to MongoDB: {e}")
        raise e
    except Exception as e:
        print(f"Unexpected error connecting to MongoDB: {e}")
        raise e

# Initialize the client
client = initialize_mongodb_client()

def get_tenant_db(tenant_id: str):
    """Return Mongo database object for a specific tenant."""
    if not tenant_id:
        raise ValueError("Tenant ID cannot be empty")
    
    db_name = f"tenant_{tenant_id}"
    return client[db_name]

def get_all_tenant_databases():
    """Get a list of all tenant databases."""
    all_dbs = client.list_database_names()
    tenant_dbs = [db for db in all_dbs if db.startswith("tenant_")]
    return tenant_dbs

def create_tenant_database(tenant_id: str):
    """Create a new tenant database and return it."""
    db = get_tenant_db(tenant_id)
    # Create a dummy collection to ensure the database is created
    db.create_collection("_metadata")
    db._metadata.insert_one({"created": True, "tenant_id": tenant_id})
    print(f"Created database for tenant: {tenant_id}")
    return db

def delete_tenant_database(tenant_id: str):
    """Delete a tenant database completely."""
    if not tenant_id:
        raise ValueError("Tenant ID cannot be empty")
    
    db_name = f"tenant_{tenant_id}"
    client.drop_database(db_name)
    print(f"Deleted database for tenant: {tenant_id}")

def check_connection():
    """Check if MongoDB connection is still active."""
    try:
        client.admin.command('ping')
        return True
    except Exception:
        return False
