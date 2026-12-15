import json
from datetime import datetime
from pathlib import Path

from airflow.decorators import dag, task

# Paths INSIDE the Airflow box (your ./data folder is connected here)
RAW_FILE = Path("/opt/airflow/data/raw/slack.json")
OUT_FILE = Path("/opt/airflow/data/processed/slack_clean.json")


@dag(
    dag_id="ingest_slack",
    start_date=datetime(2023, 1, 1),
    schedule=None,        # run only when we click the button
    catchup=False,
    tags=["chronograph"],
)
def ingest_slack():

    @task
    def extract():
        """Step 1: read the raw Slack messages."""
        with open(RAW_FILE) as f:
            records = json.load(f)
        print(f"Read {len(records)} Slack messages")
        return records

    @task
    def clean(records):
        """Step 2: put every message into one standard shape."""
        cleaned = []
        for r in records:
            cleaned.append({
                "source": "slack",
                "source_id": r["id"],
                "timestamp": r["ts"],
                "author": r["user"],
                "channel": r["channel"],
                "text": r["text"].strip(),
            })
        cleaned.sort(key=lambda item: item["timestamp"])  # oldest first
        print(f"Cleaned {len(cleaned)} messages")
        return cleaned

    @task
    def save(cleaned):
        """Step 3: save the clean messages to a new file."""
        OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
        OUT_FILE.write_text(json.dumps(cleaned, indent=2))
        print(f"Saved {len(cleaned)} messages to {OUT_FILE}")

    save(clean(extract()))


ingest_slack()