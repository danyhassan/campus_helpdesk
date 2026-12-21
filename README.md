# Campus Computer Lab Help Desk

A small fictional-data project for the CS-117 open-ended lab. It includes a static help page, a cleaned device inventory and SQLite database, staff queries, and a Python backup estimator.

## Run

- Open a terminal in this folder and run `python -m http.server 8000`.
- Visit `http://localhost:8000`.
- To inspect the data, open `helpdesk.db` in DB Browser for SQLite and run statements from `queries.sql`.
- Run `python backup_estimator.py` for the interactive backup estimate.

## Data decisions

See `report.md`. The database is created from `devices_clean.csv`; the raw starter file is retained for comparison. All names and records are fictional as required.

## Evidence still to add

Capture browser Network panel screenshots showing a successful page or stylesheet request (200) and a deliberately missing resource (404). Complete the GitHub branch/PR/classmate comment/merge and cloud share/revoke steps in `report.md`; these require your own account and classmate.
