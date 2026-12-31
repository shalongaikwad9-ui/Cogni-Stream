# CogniStream
### Developer Flow-State & Cognitive Load Analytics

CogniStream is a developer productivity analytics platform designed to track coding activity, analyze work patterns, and understand developer focus and cognitive load through activity data.

## Project Overview

Developers often face interruptions, meetings, and frequent context switching that affect productivity. CogniStream helps visualize these activities through an interactive dashboard and provides useful insights into developer workflow.

## Key Features

- **Developer Activity Tracking:** Record coding and work activities.
- **Commit Tracking:** Monitor developer commit activity.
- **Coding Hours:** View total coding time.
- **Interruption Analysis:** Track interruptions during work.
- **Focus Score:** Display an estimated developer focus score.
- **Cognitive Load:** Show an indicative cognitive-load level.
- **Interactive Dashboard:** Visualize activity through charts and metrics.
- **Weekly Reports:** View weekly productivity summaries.
- **JSON Storage:** Store project activity data using JSON files.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | Backend API |
| Pandas | Data analysis |
| Polars | Data processing |
| Plotly | Data visualization |
| HTML | Frontend structure |
| CSS | Frontend styling |
| JavaScript | Frontend functionality |
| JSON | Data storage |
| LocalStorage | Browser-side caching |

## Project Structure

```text
CogniStream/
│
├── backend/
│   └── app/
│       ├── main.py
│       └── services/
│
├── frontend/
│   ├── index.html
│   ├── css/
│   └── js/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── docs/
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/shalongaikwad9-ui/Cogni-Stream.git
cd Cogni-Stream
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Start Backend

```bash
python -m uvicorn backend.app.main:app --reload --host 127.0.0.1 --port 8000
```

Backend API:
http://127.0.0.1:8000

API Documentation:
http://127.0.0.1:8000/docs

### 6. Start Frontend

Open a second terminal:

```powershell
cd frontend
python -m http.server 5500 --bind 127.0.0.1
```

Open the dashboard:

http://127.0.0.1:5500

## Project Objectives

1. Analyze developer productivity patterns.
2. Track coding activity and work sessions.
3. Identify interruptions and context switching.
4. Understand developer focus levels.
5. Present productivity insights using visual dashboards.

## Limitations

- Activity data may require manual entry or sample data.
- Focus score is an estimated metric, not a medical or scientific measurement.
- JSON storage is intended for a lightweight project prototype.
- Automatic IDE and communication-platform integrations are not included unless separately implemented.

## Future Enhancements

- GitHub API integration.
- Automated IDE activity tracking.
- Advanced productivity analytics.
- Developer authentication.
- More detailed weekly and monthly reports.

## Author

**Shalon Gaikwad**

## Project

CogniStream – Developer Flow-State & Cognitive Load Analytics

---

*Built to understand developer productivity, focus, and workflow patterns.*
