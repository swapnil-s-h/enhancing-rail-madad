import json
import os
import uuid
from datetime import datetime
from typing import List
from app.models.complaint_model import Complaint

COMPLAINTS_FILE = "data/complaints.json"
os.makedirs("data", exist_ok=True)

# Ensure the file exists
if not os.path.exists(COMPLAINTS_FILE):
    with open(COMPLAINTS_FILE, "w") as f:
        json.dump([], f)

def save_complaint(data: dict) -> dict:
    with open(COMPLAINTS_FILE, "r") as f:
        complaints = json.load(f)

    data["id"] = str(uuid.uuid4())
    data["timestamp"] = datetime.utcnow().isoformat()
    data["status"] = "Pending"
    data["remark"] = ""

    complaints.append(data)

    with open(COMPLAINTS_FILE, "w") as f:
        json.dump(complaints, f, indent=2)

    return data


def get_all_complaints() -> List[dict]:
    """
    Retrieve all complaints stored in the JSON file.
    Returns a list of raw dictionaries (including id, timestamp, etc.).
    """
    with open(COMPLAINTS_FILE, "r") as f:
        return json.load(f)


def update_complaint_status(complaint_id: str, status: str, remark: str) -> bool:
    with open(COMPLAINTS_FILE, "r") as f:
        complaints = json.load(f)

    updated = False
    for complaint in complaints:
        if complaint.get("id") == complaint_id:
            complaint["status"] = status
            complaint["remark"] = remark
            updated = True
            break

    if updated:
        with open(COMPLAINTS_FILE, "w") as f:
            json.dump(complaints, f, indent=2)
    return updated
