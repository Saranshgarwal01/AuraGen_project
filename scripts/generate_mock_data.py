import json
from pathlib import Path

# Where we will save the files
RAW = Path("data/raw")
RAW.mkdir(parents=True, exist_ok=True)

# Pretend Slack messages (each one is a small dictionary)
slack = [
    {"id": "slack_001", "ts": "2023-01-12T10:15:00", "channel": "#infra", "user": "Priya Sharma",
     "text": "AWS bill hit $48k last month. I think we should evaluate GCP, the committed use discounts look much better."},
    {"id": "slack_002", "ts": "2023-01-12T10:40:00", "channel": "#infra", "user": "Rahul Verma",
     "text": "I'm against moving. We have deep IAM and Lambda setups on AWS, migration risk is huge."},
    {"id": "slack_003", "ts": "2023-02-03T14:05:00", "channel": "#infra", "user": "Priya Sharma",
     "text": "Ran a cost comparison. GCP with BigQuery would cut our analytics costs by 35%. Sharing the doc."},
    {"id": "slack_004", "ts": "2023-02-20T09:30:00", "channel": "#architecture", "user": "Ananya Iyer",
     "text": "I support the move to GCP, GKE is more mature than our EKS setup for what we need."},
    {"id": "slack_005", "ts": "2023-03-08T16:20:00", "channel": "#infra", "user": "Rahul Verma",
     "text": "Still worried about data egress fees during migration and vendor lock-in with BigQuery."},
    {"id": "slack_006", "ts": "2023-03-30T11:00:00", "channel": "#architecture", "user": "Vikram Singh",
     "text": "CTO approved the GCP migration. Priya will lead, target completion is Q3."},
    {"id": "slack_007", "ts": "2023-05-14T13:45:00", "channel": "#infra", "user": "Ananya Iyer",
     "text": "Started moving the staging cluster to GKE using Terraform."},
    {"id": "slack_008", "ts": "2023-07-21T17:10:00", "channel": "#infra", "user": "Priya Sharma",
     "text": "Production cutover to GCP done. Rahul's egress concerns were handled with the transfer appliance."},
]

# Pretend GitHub pull requests
github_prs = [
    {"id": "pr_101", "ts": "2023-04-10T12:00:00", "author": "Ananya Iyer",
     "title": "Add Terraform modules for GKE cluster", "body": "Introduces GCP infra as code, replaces EKS Terraform."},
    {"id": "pr_118", "ts": "2023-06-02T15:30:00", "author": "Vikram Singh",
     "title": "Migrate Postgres from RDS to Cloud SQL", "body": "Data migration scripts and cutover plan."},
    {"id": "pr_131", "ts": "2023-07-18T10:05:00", "author": "Priya Sharma",
     "title": "Switch CI/CD deploy target to GCP", "body": "Updates GitHub Actions to deploy to GKE."},
]

# Pretend Jira tickets
jira = [
    {"id": "INFRA-210", "ts": "2023-01-20T09:00:00", "reporter": "Priya Sharma",
     "title": "Evaluate GCP as AWS alternative", "description": "Cost and feature comparison for cloud migration."},
    {"id": "INFRA-245", "ts": "2023-03-31T10:00:00", "reporter": "Vikram Singh",
     "title": "Plan AWS to GCP migration", "description": "Approved by CTO. Risks: egress cost, IAM mapping."},
    {"id": "INFRA-301", "ts": "2023-07-22T08:30:00", "reporter": "Priya Sharma",
     "title": "Decommission AWS production resources", "description": "Post-cutover cleanup of EC2, RDS, Lambda."},
]

# Save each list as a .json file
for name, data in [("slack", slack), ("github_prs", github_prs), ("jira", jira)]:
    (RAW / f"{name}.json").write_text(json.dumps(data, indent=2))
    print(f"Wrote {len(data)} records -> data/raw/{name}.json")