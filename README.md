Data Engineering Git Linux Project

OVERVIEW

This project is a demonstration of Git workflows, Linux command-line operations, and Python data processing. It implements a simple data pipeline that reads event logs, validates them, and generates a summary report organized by service.

GETTING STARTED

Prerequisites

    Python 3.7 or higher
    Git
    Docker (optional, for containerized execution)
    Linux or Unix-like environment

Installation

    Clone the repository:

    git clone https://github.com/YeganehYahyavi/yeganeh-yahyavi-GitLinuxProject

    cd YourLastName-YourFirstName-GitLinuxProject

    Create and activate virtual environment:

    python3 -m venv .venv

    source .venv/bin/activate

    Install dependencies:

    pip install -r requirements.txt

USAGE

Running the Pipeline

    Ensure your virtual environment is activated

    Place your CSV file in the data/ directory with format: event_time, service, level, duration_ms, status_code

    Run the processor:

    python src/process_logs.py

    View the generated summary:

    cat output/daily_summary.csv

Running with Docker

    Build the Docker image:

    docker build -t data-pipeline:latest .

    Run the container:

    docker run data-pipeline:latest

    Extract output to local machine:

    docker run --volume ./output:/app/output data-pipeline:latest

PROJECT STRUCTURE

data/

    events.csv: Input event log file

src/

    process_logs.py: Main Python processing script

output/

    daily_summary.csv: Generated summary report

docs/

    workflow.md: Detailed workflow documentation

README.md: This file

Dockerfile: Docker container definition

.gitignore: Git ignore configuration

requirements.txt: Python dependencies

GIT WORKFLOW

This project demonstrates:

    Repository Initialization
    Branch Creation and Management
    Commits and Commit History
    Branching Strategies (feature branches, documentation branches)
    Merging and Conflict Resolution
    Pushing to Remote Repository

Key Branches Used

    main: Stable production code
    feature/log-processor: Feature development
    docs/project-guide: Documentation updates

SAMPLE DATA

The events.csv file contains entries with the following format:

event_time,service,level,duration_ms,status_code

2026-11-20 10:15:00,api,INFO,120,200

2026-11-20 10:16:00,worker,ERROR,850,500

Fields:

    event_time: Timestamp of the event
    service: Name of the service (api, worker, database)
    level: Log level (INFO, ERROR, WARNING)
    duration_ms: Processing time in milliseconds
    status_code: HTTP status code (200, 404, 500)

OUTPUT DESCRIPTION

The script generates daily_summary.csv with the following columns:

    service: Name of the service
    total_events: Total number of events for the service
    error_events: Number of events with ERROR level
    avg_duration_ms: Average duration in milliseconds

DOCUMENTATION

Refer to docs/workflow.md for comprehensive workflow documentation including:

    System information recording
    Git workflow steps
    Python execution details
    Docker execution
    Troubleshooting guide
    Deliverables checklist

CONTRIBUTING

For this assignment project:

    Create a feature branch: git switch -c feature/your-feature
    Make your changes and commit: git commit -m “description”
    Switch to main: git switch main
    Merge your branch: git merge feature/your-feature
    Resolve conflicts if necessary
    Push to GitHub: git push origin main

TESTING

To test the pipeline:

    Add sample data to data/events.csv
    Run: python src/process_logs.py
    Verify output/daily_summary.csv is created
    Check that all services are summarized correctly
    Confirm error counts are accurate

TROUBLESHOOTING

Python module not found:

    Activate virtual environment: source .venv/bin/activate
    Install requirements: pip install -r requirements.txt

CSV parsing errors:

    Verify CSV headers match expected format
    Ensure no missing columns
    Check for incomplete rows

Docker build failure:

    Verify Docker is installed: docker --version
    Check Dockerfile syntax
    Ensure requirements.txt exists

Git push rejected:

    Verify remote is configured: git remote -v
    Check branch name: git branch
    Ensure you have permission to push

LICENSE

This is an educational assignment project.

AUTHOR

Created as part of Data Engineering course assignment.

## Running Tests
```bash
pytest tests/ -v

