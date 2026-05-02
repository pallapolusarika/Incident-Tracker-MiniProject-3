# IT Incident Auto-Triage & Tracker

##  Overview
This project is a Python-based command-line application that simulates how IT operations teams handle incidents.
It:
- Reads incidents from a JSON file
- Classifies each incident using regex (type & severity)
- Creates mock tickets in ServiceNow, Jira, and Azure Boards
- Generates an HTML report and JSON summary

##  Features

-  Regex-based classification (Network, Security, App, General)
-  Severity detection (Critical, High, Medium, Low)
-  Object-Oriented Design (Inheritance & Polymorphism)
-  Batch processing of incidents
-  Retry & Logging decorators
-  HTML Report generation
-  JSON export
-  Mock API integrations

##  Technologies Used

- Python 3.x
- Standard Libraries (json, datetime, functools, pathlib, logging)
- Regex (re module)

##  Project Structure

Batch7_SarikaPallapolu_Incident_Tracker_MiniProject_3/
│
├── data/                  # Input JSON files (incidents)
├── models/                # OOP classes (Incident, etc.)
├── services/              # Business logic & integrations
├── utils/                 # Helper functions, decorators
├── output/                # Generated reports (HTML, JSON)
├── Screenshots_Jira/      # Jira board screenshots
│     └── BoardView.png
│
├── main.py                # Entry point of the application
├── config.py              # Configuration settings
├── README.md              # Project documentation