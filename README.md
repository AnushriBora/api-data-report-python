# api-data-report-python

A lightweight Python pipeline that fetches user records from `jsonplaceholder.typicode.com/users` and exports them to `users_report.csv`.

## How It Runs
- **Automated (GitHub Actions):** `.github/workflows/update-report.yml` runs on a daily schedule (`0 6 * * *`) and on manual dispatch, then commits the updated `users_report.csv`.
- **Manual / Local:**
  ```bash
  pip install -r requirements.txt
  python app.py
  #Try this code once
