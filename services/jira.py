from utils.decorators import log_call, retry
from config import MOCK_API

@log_call
@retry(times=3)
def create_ticket(incident):
    payload = {
        "summary": incident.title,
        "description": incident.description,
        "project": {"key": "IT"},
        "issuetype": {"name": "Bug"},
        "priority": {"name": incident.severity}
    }

    if MOCK_API:
        print("Jira Payload:", payload)
        return f"MOCK-JIRA-{incident.id}"

    return None

