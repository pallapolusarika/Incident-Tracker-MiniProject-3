from utils.helpers import load_json
from utils.classifier import detect_type
from models.incident import (
    NetworkIncident,
    AppIncident,
    SecurityIncident,
    GeneralIncident,
    batch_incidents
)
from models.report import ReportGenerator

from services.servicenow import create_ticket as snow_create
from services.jira import create_ticket as jira_create
from services.azure_boards import create_ticket as azure_create


def create_incident_object(record):
    text = f"{record['title']} {record['description']}"
    incident_type = detect_type(text)

    args = (
        record["id"],
        record["title"],
        record["description"],
        record["reported_by"],
        record["timestamp"],
        record["assigned_team"]
    )

    if incident_type == "network":
        return NetworkIncident(*args)
    elif incident_type == "security":
        return SecurityIncident(*args)
    elif incident_type == "app":
        return AppIncident(*args)
    else:
        return GeneralIncident(*args)


def main():
    print(" Loading incidents...")

    records = load_json("data/incidents.json")

    incidents = []

    # Create objects + classify
    for record in records:
        incident = create_incident_object(record)
        incident.classify()
        incidents.append(incident)

    print(" Classification completed")

    # Sort by severity
    incidents.sort()

    print(" Creating tickets in batches...")

    for batch in batch_incidents(incidents, batch_size=3):
        for incident in batch:
            incident.ticket_ids["snow"] = snow_create(incident)
            incident.ticket_ids["jira"] = jira_create(incident)
            incident.ticket_ids["azure"] = azure_create(incident)

    print(" Ticket creation completed")

    # Generate report
    report = ReportGenerator(incidents)
    report.generate_html()
    report.export_json()

    print(" Project completed successfully!")


if __name__ == "__main__":
    main()