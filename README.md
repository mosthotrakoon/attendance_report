# Attendance Report

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=flat&logo=pandas&logoColor=white)

A simple class check-in web app built with Streamlit. Students type the last 4 digits of their student ID, and the app records attendance for the day and shows a live check-in log.

<!-- Add a screenshot here, e.g. ![screenshot](docs/screenshot.png) -->

## Features

- Accepts only 4-digit IDs and rejects duplicates for the same day
- Creates new record files automatically each day
- Shows today's check-in log as a styled table

## Output files

| Folder | File | Content |
|---|---|---|
| `attendance_record/` | `attendance_DDMMYYYY.txt` | Sorted list of student IDs that checked in |
| `log/` | `log_DDMMYYYY.txt` | Order, student ID, and timestamp of each check-in (tab-separated) |

Both folders are created on first run and are excluded from git because they contain student data.

## Run

```bash
pip install -r requirements.txt
streamlit run main.py
```

Open the URL Streamlit prints (by default http://localhost:8501). To let students check in from their phones on the same network, share the Network URL instead.
