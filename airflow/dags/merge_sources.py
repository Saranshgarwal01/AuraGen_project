import json
from datetime import datetime
from pathlib import Path

from airflow.decorators import dag, task

PROCESSED = Path("/opt/airflow/data/processed")
FILES = ["slack_clean.json", "github_clean.json", "jira_clean.json"]
OUT_FILE = PROCESSED / "all_events.json"


@dag(
    dag_id="merge_sources",
    start_date=datetime(2023, 1, 1),
    schedule=None,
    catchup=False,
    tags=["chronograph"],
)
def merge_sources():

    @task
    def merge():
        events = []
        for name in FILES:
            with open(PROCESSED / name) as f:
                events.extend(json.load(f))
        events.sort(key=lambda e: e["timestamp"])  # one timeline, oldest first
        OUT_FILE.write_text(json.dumps(events, indent=2))
        print(f"Merged {len(events)} events into {OUT_FILE}")

    merge()


merge_sources()