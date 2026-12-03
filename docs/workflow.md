Data Engineering Pipeline - Workflow Documentation

PROJECT OVERVIEW

This project demonstrates Git workflows, Linux operations, and data processing using Python. The pipeline reads event logs from a CSV file, validates the data, and generates a daily summary report.

SYSTEM INFORMATION

Before starting, record your system details:

Hostname: (run: hostnamectl)

OS: (run: cat /etc/os-release)

Kernel Version: (run: uname -r)

Disk Space: (run: df -h)

Memory: (run: free -h)

Uptime: (run: uptime)

PROJECT STRUCTURE

data/

    events.csv: Sample event log data with 20+ rows

src/

    process_logs.py: Main Python script for data processing

output/

    daily_summary.csv: Generated summary report

docs/

    workflow.md: This documentation file

Dockerfile: Container configuration

README.md: Project readme

.gitignore: Git ignore rules

GIT WORKFLOW STEPS

    Initialize Repository
        Run: git init
        Configure user: git config user.name “Yeganeh Yahyavi”
        Configure email: git config user.email “yahyaviyeganeh78@gmail.com”

    Create Branches
        Main branch for stable code
        Feature branches for new features (feature/log-processor)
        Documentation branches (docs/project-guide)

    Make Commits
        Commit data setup: git commit -m “data: add event logs”
        Commit code changes: git commit -m “feat: add processing logic”
        Commit documentation: git commit -m “docs: add workflow guide”

    Merge Branches
        Switch to main: git switch main
        Merge feature: git merge feature/log-processor
        Resolve conflicts if needed

    Push to GitHub
        Add remote: git remote add origin https://github.com/YeganehYahyavi/yeganeh-yahyavi-GitLinuxProject
        Push to GitHub: git push -u origin main

PYTHON SCRIPT EXECUTION

    Activate virtual environment:

    source .venv/bin/activate

    Run the processor:

    python src/process_logs.py

    Check output:

    cat output/daily_summary.csv

EXPECTED OUTPUT FORMAT

The output CSV should contain:

service,total_events,error_events,avg_duration_ms

api,8,2,185.5

worker,5,2,275.0

database,4,2,562.5

DOCKER EXECUTION

    Build image:

    docker build -t data-pipeline:latest .

    Run container:

    docker run data-pipeline:latest

    Extract output:

    docker run --volume ./output:/app/output data-pipeline:latest

COMMON GIT COMMANDS REFERENCE

git status - Check current status

git log - View commit history

git branch - List branches

git switch <branch> - Switch branches

git merge <branch> - Merge branches

git add . - Stage all changes

git commit -m “message” - Create commit

git push - Push to remote

git pull - Pull from remote

TROUBLESHOOTING

Issue: Python script not found

Solution: Ensure you are in the correct directory and have activated the virtual environment

Issue: CSV parsing error

Solution: Check that CSV headers match the script expectations

Issue: Merge conflict

Solution: Edit the conflicted file, resolve differences, and commit

DELIVERABLES CHECKLIST

Complete all items before submission:

    Project repository created on GitHub
    All project files committed and pushed
    Data folder contains 20+ valid CSV rows
    Python script validates and processes data correctly
    Docker builds successfully
    docs/workflow.md contains this documentation
    README.md has usage instructions
    .gitignore prevents Python cache files from being committed
    Multiple branches created and merged successfully
    At least one merge conflict resolved manually

