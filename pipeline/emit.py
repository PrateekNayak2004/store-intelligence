import csv
import json
from datetime import datetime

def save_count(count):
    with open("data/customer_counts.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([datetime.now(), count])

    event = {
        "event_id": str(datetime.now().timestamp()),
        "visitor_id": f"visitor_{count}",
        "store_id": "store_001",
        "event_type": "customer_count",
        "timestamp": datetime.now().isoformat()
    }

    with open("data/events.jsonl", "a") as f:
        f.write(json.dumps(event) + "\n")