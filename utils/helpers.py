import json
from functools import reduce


def load_json(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def save_json(file_path, data):
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def get_critical_incidents(incidents):
    return list(filter(lambda i: i.severity == "critical", incidents))


def build_jira_payloads(incidents):
    return list(map(lambda i: i.to_dict(), incidents))


def count_by_team(incidents):
    return reduce(
        lambda acc, i: {**acc, i.assigned_team: acc.get(i.assigned_team, 0) + 1},
        incidents,
        {}
    )