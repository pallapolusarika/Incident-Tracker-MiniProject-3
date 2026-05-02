from utils.decorators import log_call, retry
from config import MOCK_API

@log_call
@retry(times=3)
def create_ticket(incident):
    payload = [
        {"op": "add", "path": "/fields/System.Title", "value": incident.title},
        {"op": "add", "path": "/fields/System.AssignedTo", "value": incident.assigned_team},
        {"op": "add", "path": "/fields/Microsoft.VSTS.Common.Priority", "value": 1}
    ]

    if MOCK_API:
        print("Azure Payload:", payload)
        return f"MOCK-AZURE-{incident.id}"

    return None