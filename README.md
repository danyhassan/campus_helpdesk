# Campus Computer Lab Help Desk

A small fictional-data project for the CS-117 open-ended lab. It includes a static help page, a cleaned device inventory and SQLite database, staff queries, and a Python backup estimator.

## Run

- Open a terminal in this folder and run `python -m http.server 8000`.
- Visit `http://localhost:8000`.
- To inspect the data, open `helpdesk.db` in DB Browser for SQLite and run statements from `queries.sql`.
- Run `python backup_estimator.py` for the interactive backup estimate.

## Data decisions

See `report.md`. The database is created from `devices_clean.csv`; the raw starter file is retained for comparison. All names and records are fictional as required.

## Evidence and completion notes

Browser Network evidence is saved in `open_200.png` and `open_404.png`. The Google Drive view-only link was changed back to Restricted; see `report.md`. Pull request #1 was merged. A classmate review comment was not obtained; see the report for this remaining rubric limitation.
