# 📄 Multi-Tenant Campaign Database Architecture (MongoDB)

## 1. Overview
This database architecture is designed for an AI-powered campaign management application.  
Key requirements:
- **Multi-tenant** (each tenant has its own database)
- **Support multiple campaigns per user**
- **Support multiple ad sets per campaign**
- **Support multiple ads per ad set**
- **Scalable, query-efficient structure**

## 2. Multi-Tenant Approach
- **Each tenant gets its own MongoDB database**.
- Database name format:  
  ```
  tenant_<TENANT_ID>
  ```
- This ensures **data isolation** and makes it easy to scale horizontally.

## 3. Collections per Tenant
Inside each tenant database, we will have **three main collections**:

1. **`campaigns`** – Stores campaign-level metadata.
2. **`adsets`** – Stores ad set configurations linked to campaigns.
3. **`ads`** – Stores ads linked to ad sets.

## 4. Collection Schemas

### 4.1 Campaigns Collection (`campaigns`)
**Document Structure:**
```json
{
  "campaign_id": "string (unique)",  
  "tenant_id": "string",  
  "name": "string",  
  "objective": "enum: [BRAND_AWARENESS, CONVERSIONS, LEAD_GENERATION, TRAFFIC, VIDEO_VIEWS, POST_ENGAGEMENT, REACH, PAGE_LIKES, APP_INSTALLS]",  
  "status": "enum: [ACTIVE, PAUSED, DELETED]",  
  "special_ad_categories": ["string"],  
  "buying_type": "enum: [AUCTION, FIXED_CPM, RESERVED]",  
  "total_budget": "integer",  
  "campaign_duration_days": "integer",  
  "start_time": "ISO8601 datetime",  
  "stop_time": "ISO8601 datetime or null",  
  "created_at": "timestamp",  
  "updated_at": "timestamp"
}
```

### 4.2 Ad Sets Collection (`adsets`)
**Document Structure:**
```json
{
  "adset_id": "string (unique)",  
  "tenant_id": "string",  
  "campaign_id": "string",  
  "name": "string",  
  "status": "enum: [ACTIVE, PAUSED, DELETED]",  
  "daily_budget": "integer",  
  "lifetime_budget": "integer",  
  "billing_event": "enum: [APP_INSTALLS, IMPRESSIONS, LINK_CLICKS, PURCHASE]",  
  "bid_strategy": "enum: [LOWEST_COST_WITHOUT_CAP, LOWEST_COST_WITH_BID_CAP, TARGET_COST]",  
  "bid_amount": "integer",  
  "optimization_goal": "enum: [OFFSITE_CONVERSIONS, APP_INSTALLS, PAGE_LIKES, LINK_CLICKS, VIDEO_VIEWS]",  
  "start_time": "ISO8601 datetime",  
  "end_time": "ISO8601 datetime or null",  
  "targeting": {
    "age_min": "integer",  
    "age_max": "integer",  
    "genders": ["male", "female"],  
    "geo_locations": {
      "countries": ["string"],  
      "cities": [{"key": "string", "radius": "integer", "distance_unit": "string"}]
    }
  },  
  "created_at": "timestamp",  
  "updated_at": "timestamp"
}
```

### 4.3 Ads Collection (`ads`)
**Document Structure:**
```json
{
  "ad_id": "string (unique)",  
  "tenant_id": "string",  
  "adset_id": "string",  
  "name": "string",  
  "status": "enum: [ACTIVE, PAUSED, DELETED]",  
  "creative": {
    "object_story_spec": {
      "page_id": "string",  
      "instagram_actor_id": "string",  
      "link_data": {
        "message": "string",  
        "link": "string (URL)",  
        "child_attachments": [
          {
            "link": "string (URL)",  
            "image_hash": "string",  
            "name": "string"
          }
        ],  
        "call_to_action": {
          "type": "enum: [SHOP_NOW, LEARN_MORE, SIGN_UP, DOWNLOAD, WATCH_MORE]",  
          "value": {"link": "string (URL)"}
        }
      }
    }
  },  
  "created_at": "timestamp",  
  "updated_at": "timestamp"
}
```

## 5. Relationships
Although MongoDB is non-relational, relationships are maintained via **IDs**:

- **`campaigns`** → `campaign_id` is referenced by `adsets.campaign_id`
- **`adsets`** → `adset_id` is referenced by `ads.adset_id`

## 6. Indexing
To ensure fast lookups:
```javascript
db.campaigns.createIndex({ campaign_id: 1 });
db.adsets.createIndex({ campaign_id: 1 });
db.ads.createIndex({ adset_id: 1 });
```

## 7. Example Tenant Database Layout
```
tenant_T001
 ├── campaigns
 │    └── {...}
 ├── adsets
 │    └── {...}
 └── ads
      └── {...}

tenant_T002
 ├── campaigns
 ├── adsets
 └── ads
```
