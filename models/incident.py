from datetime import datetime
from utils.classifier import detect_type, detect_severity


class Incident:
    severity_order = {
        "critical": 0,
        "high": 1,
        "medium": 2,
        "low": 3
    }

    def __init__(self, id, title, description, reported_by, timestamp, assigned_team):
        self.id = id
        self.title = title
        self.description = description
        self.reported_by = reported_by
        self.timestamp = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
        self.assigned_team = assigned_team
        self._severity = None
        self.type = "general"
        self.ticket_ids = {}

    def classify(self):
        raise NotImplementedError("Subclasses must implement classify()")

    @property
    def severity(self):
        return self._severity

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "reported_by": self.reported_by,
            "timestamp": self.timestamp.isoformat(),
            "assigned_team": self.assigned_team,
            "type": self.type,
            "severity": self.severity,
            "ticket_ids": self.ticket_ids
        }

    def __str__(self):
        return f"{self.id} - {self.title} ({self.severity})"

    def __repr__(self):
        return f"Incident(id={self.id}, type={self.type}, severity={self.severity})"

    def __lt__(self, other):
        return self.severity_order[self.severity] < self.severity_order[other.severity]

    @staticmethod
    def validate_json_record(record):
        required = ["id", "title", "description", "reported_by", "timestamp", "assigned_team"]
        return all(field in record and record[field] for field in required)


class NetworkIncident(Incident):
    def __init__(self, *args, affected_host=None, protocol=None):
        super().__init__(*args)
        self.affected_host = affected_host
        self.protocol = protocol

    def classify(self):
        text = f"{self.title} {self.description}"
        self.type = "network"
        self._severity = detect_severity(text)
        return self.type, self.severity

    def escalate(self):
        return f"Escalating {self.id} to on-call network team."


class AppIncident(Incident):
    def __init__(self, *args, app_name=None, error_code=None):
        super().__init__(*args)
        self.app_name = app_name
        self.error_code = error_code

    def classify(self):
        text = f"{self.title} {self.description}"
        self.type = "app"
        self._severity = detect_severity(text)
        return self.type, self.severity

    def get_stack_trace(self):
        return f"Stack trace snippet for {self.id}: simulated log details."


class SecurityIncident(Incident):
    def __init__(self, *args, threat_type=None, source_ip=None):
        super().__init__(*args)
        self.threat_type = threat_type
        self.source_ip = source_ip

    def classify(self):
        text = f"{self.title} {self.description}"
        self.type = "security"
        self._severity = detect_severity(text)
        return self.type, self.severity

    def notify_soc(self):
        return f"SOC notified for {self.id}."


class GeneralIncident(Incident):
    def classify(self):
        text = f"{self.title} {self.description}"
        self.type = "general"
        self._severity = detect_severity(text)
        return self.type, self.severity


class IncidentIterator:
    def __init__(self, incidents, severity=None):
        self.incidents = [
            incident for incident in incidents
            if severity is None or incident.severity == severity
        ]
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.incidents):
            raise StopIteration

        incident = self.incidents[self.index]
        self.index += 1
        return incident


def batch_incidents(incidents, batch_size=3):
    for i in range(0, len(incidents), batch_size):
        yield incidents[i:i + batch_size]