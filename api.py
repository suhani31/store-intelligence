from fastapi import FastAPI
import json
from datetime import datetime

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Store Intelligence System Running"
    }


@app.get("/analytics")
def analytics():
    with open("analytics.json", "r") as f:
        return json.load(f)


@app.get("/advanced-analytics")
def advanced_analytics():
    with open("advanced_analytics.json", "r") as f:
        return json.load(f)


@app.get("/stores/{store_id}/metrics")
def metrics(store_id: str):

    with open("advanced_analytics.json", "r") as f:
        data = json.load(f)

    return {
        "store_id": store_id,
        "unique_visitors": data["total_unique_visitors"],
        "total_events": data["total_events"],
        "average_appearances": data["average_appearances"]
    }


@app.get("/stores/{store_id}/funnel")
def funnel(store_id: str):

    with open("advanced_analytics.json", "r") as f:
        data = json.load(f)

    visitors = data["total_unique_visitors"]

    return {
        "store_id": store_id,
        "store_entries": visitors,
        "browsing_stage": int(visitors * 0.8),
        "engaged_customers": int(visitors * 0.6),
        "checkout_stage": int(visitors * 0.4)
    }


@app.get("/health")
def health():

    return {
        "status": "healthy",
        "last_checked": datetime.now().isoformat(),
        "store_status": "active"
    }