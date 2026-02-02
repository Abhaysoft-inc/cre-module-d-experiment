Goal: Build a Human-in-the-Loop review app that lets a maintainer approve, reject, or correct AI-flagged security knowledge in under 3 seconds per item, and logs decisions to a JSONL file.

### Endpoints

GET  /review/next
POST /review/approve
POST /review/reject
POST /review/correct


POST /review/approve
{
  "id": "item_001"
}

POST /review/correct
{
  "id": "item_001",
  "correct_cre": "CRE-512"
}

