import json

with open("events.json", "r") as f:
    events = json.load(f)

people = {}

for event in events:
    tid = event["track_id"]

    if tid not in people:
        people[tid] = 0

    people[tid] += 1

most_active_id = max(people, key=people.get)

summary = {
    "camera_id": "CAM_1",
    "total_unique_visitors": len(people),
    "total_events": len(events),

    "most_active_visitor": {
        "track_id": most_active_id,
        "appearances": people[most_active_id]
    },

    "average_appearances": round(
        sum(people.values()) / len(people),
        2
    ),

    "visitor_details": people
}

with open("advanced_analytics.json", "w") as f:
    json.dump(summary, f, indent=4)

print(summary)