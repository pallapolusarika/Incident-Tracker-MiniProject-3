import json
from pathlib import Path
from datetime import datetime
from collections import Counter


class ReportGenerator:
    def __init__(self, incidents):
        self.incidents = incidents

    def _summary(self):
        type_counts = Counter(i.type for i in self.incidents)
        severity_counts = Counter(i.severity for i in self.incidents)
        return type_counts, severity_counts

    def generate_html(self, file_path="output/report.html"):
        Path("output").mkdir(parents=True, exist_ok=True)

        type_counts, severity_counts = self._summary()
        generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        type_items = "".join(
            f"<li><b>{key.title()}:</b> {value}</li>"
            for key, value in type_counts.items()
        )

        severity_items = "".join(
            f"<li><b>{key.title()}:</b> {value}</li>"
            for key, value in severity_counts.items()
        )

        rows = ""
        for i in self.incidents:
            tickets = (
                f"ServiceNow - {i.ticket_ids.get('snow', 'N/A')}<br>"
                f"Jira - {i.ticket_ids.get('jira', 'N/A')}<br>"
                f"Azure Boards - {i.ticket_ids.get('azure', 'N/A')}"
            )

            rows += f"""
            <tr>
                <td>{i.id}</td>
                <td>{i.title}</td>
                <td>{i.type.title()}</td>
                <td>{i.severity.title()}</td>
                <td>{i.assigned_team}</td>
                <td>{tickets}</td>
                <td>None</td>
            </tr>
            """

        html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>IT Incident Auto-Triage Report</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 30px;
            background-color: #f5f7fb;
            color: #222;
        }}
        h1 {{
            color: #2b6cb0;
            border-bottom: 3px solid #2b6cb0;
            padding-bottom: 10px;
        }}
        h2 {{
            color: #2b6cb0;
            margin-top: 30px;
        }}
        .box {{
            background: white;
            border: 1px solid #d6dce5;
            padding: 15px;
            margin-bottom: 20px;
            border-radius: 5px;
        }}
        ul {{
            line-height: 1.7;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            background: white;
            font-size: 14px;
        }}
        th {{
            background-color: #e9eef6;
            color: #222;
            padding: 10px;
            border: 1px solid #cfd6df;
            text-align: left;
        }}
        td {{
            padding: 10px;
            border: 1px solid #cfd6df;
            vertical-align: top;
        }}
        tr:nth-child(even) {{
            background-color: #f8fafc;
        }}
        .footer {{
            text-align: center;
            margin-top: 25px;
            color: #777;
            font-size: 13px;
        }}
    </style>
</head>
<body>

    <h1>IT Incident Auto-Triage & Tracker Report</h1>

    <div class="box">
        <b>Generated at:</b> {generated_at}
    </div>

    <h2>Summary</h2>
    <div class="box">
        <p><b>Total incidents processed:</b> {len(self.incidents)}</p>

        <h3>Count by type</h3>
        <ul>
            {type_items}
        </ul>

        <h3>Count by severity</h3>
        <ul>
            {severity_items}
        </ul>
    </div>

    <h2>Incident details</h2>
    <table>
        <tr>
            <th>Incident ID</th>
            <th>Title</th>
            <th>Type</th>
            <th>Severity</th>
            <th>Assigned Team</th>
            <th>Tickets</th>
            <th>Notes</th>
        </tr>
        {rows}
    </table>

    <div class="footer">
        IT Incident Auto-Triage & Tracker - Mini Project 3
    </div>

</body>
</html>
"""

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(html)

        print(f"HTML report generated at {file_path}")

    def export_json(self, file_path="output/report.json"):
        Path("output").mkdir(parents=True, exist_ok=True)

        data = [i.to_dict() for i in self.incidents]

        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

        print(f"JSON report exported at {file_path}")