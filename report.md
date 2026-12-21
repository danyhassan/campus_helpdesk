# Campus Computer Lab Help Desk — Lab Report

## 1. Design and choices

I made a static, single-page help desk because students need clear reporting steps and staff can host it with Python's built-in server. The page asks users to provide a device ID and symptom while avoiding passwords and private records. A separate CSS file provides the required stylesheet link. The device inventory uses a small CSV and SQLite database so it remains easy to inspect in DB Browser. The estimator follows the input, loop, decision and calculation patterns practiced in earlier labs, with multiple backup copies as its added feature.

## 2. Browser request evidence

Evidence captured in `open_200.png` and `open_404.png`. The successful `styles.css` request returned 200 (the cached document showed 304); the deliberately missing `missing-demo.txt` request returned 404.

A 404 means the server answered the request but could not find that particular path. The successful page/CSS response proves the server is reachable; a missing resource does not mean the whole server is down.

## 3. Data cleaning and query results

- Trimmed surrounding spaces in D202's device type and standardized device types to title case (`Desktop`, `Laptop`).
- Standardized statuses to title case (`active` → `Active`).
- Removed the second D203 row because the ID is duplicated; retained the first complete record (`Printer`, `Repair`, `Lab A`). The duplicate's blank status did not replace the complete record.
- No status value remains missing after retaining the complete D203 record. If the duplicate were a separate device, it would need a corrected unique ID from staff; the source does not provide one.

Query results from the clean file:

1. **Devices needing repair:** D203 Printer — Lab A; D206 Desktop — Bilal.
2. **Counts by status:** Active 3; Repair 2; Spare 1.
3. **Active laptops:** D201 — Ali; D204 — Hina.

## 4. Program test cases

| Case | Input | Prediction | Actual result |
|---|---|---|---|
| Normal | 2 files: 512 MB, 256 MB; 1 GB available; 8 Mbps; 2 copies | 1536 MB = 1.5 GB; does not fit by 0.5 GB; 1536 seconds | Total size 1536.00 MB (1.500 GB); DOES NOT FIT with 0.500 GB shortfall; estimate 1536.0 seconds (25.60 minutes). |
| Invalid then valid | File count `0`, then `1`; file size `-4`, then `100`; available `1`; speed `10`; copies `1` | Reject zero and negative entries; accept corrected values; 100 MB fits; estimate 80 seconds | The program rejected `0` files and `-4` MB, then accepted corrected values. It reported 100.00 MB (0.098 GB), FITS with 0.902 GB remaining, and 80.0 seconds (1.33 minutes). |
| Long-transfer feature | 1 file at 5000 MB; 10 GB available; 10 Mbps; 1 copy | Fits in storage; estimate 4000 seconds and show the one-hour warning | FITS with 5.117 GB remaining; 4000.0 seconds (66.67 minutes); long-transfer warning displayed. |

The estimator rejects non-numeric and non-positive values. Time is ideal transfer time from the brief's formula; real transfers may take longer.

## 5. Cloud and virtual machine plan

| Item | Location/service model | Reason |
|---|---|---|
| Working database and active CSV | Local lab computer (no hosted service) | Fast staff access; restrict OS account access and keep a separate backup. |
| Encrypted backup copy | University-approved cloud storage, SaaS | Managed file storage and sharing; use fictional records only for this exercise. |
| Linux practice environment | VirtualBox or another approved desktop hypervisor on a lab PC | Isolated VM for safe tool practice; use snapshots and no sensitive data. |

| Risk | Reduction |
|---|---|
| Shared link exposes records | Use fictional data, view-only access, named recipients if available, and revoke the link after the demonstration. |
| Cloud account compromise | Enable MFA and use a unique password; follow university account rules. |
| VM malware or unsafe changes affect host | Use a snapshot, avoid shared folders/clipboard when unnecessary, and revert after practice. |

**Sharing task completed:** I uploaded the fictional `devices_clean.csv` to Google Drive, set General access to “Anyone with the link — Viewer,” then changed it back to “Restricted” to remove link access.

## 6. Problem and improvement

The starter data contains a repeated D203 ID, with one complete row and one blank-status row. I retained the complete row and documented that the second row needs a corrected ID if it represents another device. I would improve the project by adding a controlled staff form that validates a device ID before saving an issue.

## 7. GitHub completion

The project is in the `danyhassan/campus_helpdesk` repository and has multiple meaningful commits. Pull request [#1](https://github.com/danyhassan/campus_helpdesk/pull/1), from `feature/long-transfer-warning` into `main`, was merged. No classmate review comment was obtained, so that part of the assignment requirement remains incomplete.
