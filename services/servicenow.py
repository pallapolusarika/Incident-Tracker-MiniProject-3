from utils.decorators import log_call, retry
from config import MOCK_API

@log_call
@retry(times=3)
def create_ticket(incident):
    payload = {
        "short_description": incident.title,
        "description": incident.description,
        "urgency": 1 if incident.severity == "critical" else 2,
        "category": incident.type,
        "assignment_group": incident.assigned_team
    }

    if MOCK_API:
        print("ServiceNow Payload:", payload)
        return f"MOCK-SNOW-{incident.id}"

    # real API (not used here)
    return None