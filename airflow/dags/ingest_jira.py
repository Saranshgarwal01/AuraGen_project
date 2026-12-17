import json
from datetime import datetime
from pathlib import Path

from airflow.decorators import dag, task

RAW_FILE = Path("/opt/airflow/data/raw/jira.json")
OUT_FILE = Path("/opt/airflow/data/processed/jira_clean.json")


@dag(
    dag_id="ingest_jira",
    start_date=datetime(2023, 1, 1),
    schedule=None,
    catchup=False,
    tags=["chronograph"],
)
def ingest_jira():

    @task
    def extract():
        with open(RAW_FILE) as f:
            records = json.load(f)
        print(f"Read {len(records)} Jira tickets")
        return records

    @task
    def clean(records):
        cleaned = []
        for r in records:
            cleaned.append({
                "source": "jira",
                "source_id": r["id"],
                "timestamp": r["ts"],
                "author": r["reporter"],
                "channel": "jira-infra",
                "text": f'{r["title"].strip()}. {r["description"].strip()}',
            })
        cleaned.sort(key=lambda item: item["timestamp"])
        return cleaned

    @task
    def save(cleaned):
        OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
        OUT_FILE.write_text(json.dumps(cleaned, indent=2))
        print(f"Saved {len(cleaned)} records to {OUT_FILE}")

    save(clean(extract()))


ingest_jira()