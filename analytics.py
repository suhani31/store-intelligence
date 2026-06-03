import json

with open("events.json", "r") as f:
    events = json.load(f)

unique_people = set()

for event in events:
    unique_people.add(event["track_id"])

summary = {
    "camera_id": "CAM_1",
    "total_unique_visitors": len(unique_people),
    "total_events": len(events)
}

print(summary)

with open("analytics.json", "w") as f:
    json.dump(summary, f, indent=4)