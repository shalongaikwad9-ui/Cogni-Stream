from fastapi.responses import StreamingResponse
from io import BytesIO

from backend.app.services.export_reports import (
    create_csv_report,
    create_pdf_report
)

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.app.services.analytics import get_productivity_analytics

from datetime import datetime
from datetime import date, timedelta
from typing import Literal

from pydantic import BaseModel, Field

from backend.app.services.json_storage import read_json, write_json

# Create FastAPI application
app = FastAPI(
    title="CogniStream API",
    description="Developer Flow-State & Cognitive Load Analytics",
    version="1.0.0"
)

# Allow frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Welcome to CogniStream API",
        "project": "Developer Flow-State & Cognitive Load Analytics",
        "status": "Running Successfully"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "CogniStream"
    }


@app.get("/api/dashboard")
def dashboard():
    return {
        "total_commits": 25,
        "coding_hours": 6.5,
        "focus_sessions": 8,
        "interruptions": 12,
        "cognitive_load": "Moderate"
    }

@app.get("/api/analytics")
def analytics():

    result = get_productivity_analytics()

    return {
        "success": True,
        "project": "CogniStream",
        "analytics": result
    }


# Activity Tracking Model

class ActivityInput(BaseModel):

    event_type: Literal["coding", "meeting", "break"]

    application: str = Field(
        default="VS Code",
        min_length=1,
        max_length=100
    )

    duration_minutes: int = Field(
        gt=0,
        le=1440
    )


# Save developer activity

@app.post("/api/events")
def add_activity(activity: ActivityInput):

    events = read_json("events.json")

    next_id = max(
        [event.get("event_id", 0) for event in events],
        default=0
    ) + 1

    new_event = {
        "event_id": next_id,
        "developer": "Developer A",
        "event_type": activity.event_type,
        "application": activity.application,
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "duration_minutes": activity.duration_minutes
    }

    events.append(new_event)

    write_json("events.json", events)

    return {
        "success": True,
        "message": "Activity saved successfully!",
        "activity": new_event
    }


# Get all recorded activities

@app.get("/api/events")
def get_activities():

    return {
        "success": True,
        "total": len(read_json("events.json")),
        "events": read_json("events.json")
    }


# Step 10 - Activity History API

@app.get("/api/events/history")
def activity_history(selected_date: datetime | None = None):

    events = read_json("events.json")

    # Filter activities by date when provided
    if selected_date:
        events = [
            event for event in events
            if event.get("timestamp", "").startswith(
                selected_date.isoformat()
            )
        ]

    # Sort newest activity first
    events = sorted(
        events,
        key=lambda event: event.get("timestamp", ""),
        reverse=True
    )

    total_minutes = sum(
        event.get("duration_minutes", 0)
        for event in events
    )

    return {
        "success": True,
        "total_records": len(events),
        "total_minutes": total_minutes,
        "events": events
    }


# Step 11 - Weekly Productivity Report

@app.get("/api/reports/weekly")
def weekly_report(week_date: date | None = None):

    # Use current date if no date is provided
    today = week_date or date.today()

    # Calculate Monday and Sunday
    week_start = today - timedelta(days=today.weekday())
    week_end = week_start + timedelta(days=6)

    events = read_json("events.json")
    commits = read_json("commits.json")
    messages = read_json("messages.json")

    # Filter records for selected week
    weekly_events = [
        item for item in events
        if week_start.isoformat()
        <= item.get("timestamp", "")[:10]
        <= week_end.isoformat()
    ]

    weekly_commits = [
        item for item in commits
        if week_start.isoformat()
        <= item.get("timestamp", "")[:10]
        <= week_end.isoformat()
    ]

    weekly_messages = [
        item for item in messages
        if week_start.isoformat()
        <= item.get("timestamp", "")[:10]
        <= week_end.isoformat()
    ]

    # Calculate activity totals
    coding_minutes = sum(
        item["duration_minutes"]
        for item in weekly_events
        if item["event_type"] == "coding"
    )

    meeting_count = sum(
        1 for item in weekly_events
        if item["event_type"] == "meeting"
    )

    break_minutes = sum(
        item["duration_minutes"]
        for item in weekly_events
        if item["event_type"] == "break"
    )

    # Daily coding minutes
    daily_coding = {}

    for item in weekly_events:

        if item["event_type"] == "coding":

            activity_date = item["timestamp"][:10]

            daily_coding[activity_date] = (
                daily_coding.get(activity_date, 0)
                + item["duration_minutes"]
            )

    # Include all seven days
    daily_report = []

    for day_number in range(7):

        current_day = week_start + timedelta(days=day_number)

        daily_report.append({
            "date": current_day.isoformat(),
            "coding_minutes": daily_coding.get(
                current_day.isoformat(), 0
            )
        })

    return {
        "success": True,
        "week_start": week_start.isoformat(),
        "week_end": week_end.isoformat(),
        "coding_hours": round(coding_minutes / 60, 2),
        "meeting_count": meeting_count,
        "break_minutes": break_minutes,
        "total_commits": len(weekly_commits),
        "interruptions": len(weekly_messages),
        "total_events": len(weekly_events),
        "daily_report": daily_report
    }

@app.get("/api/export/csv")
def export_csv():

    csv_data = create_csv_report()

    return StreamingResponse(
        BytesIO(csv_data.encode("utf-8")),
        media_type="text/csv",
        headers={
            "Content-Disposition":
            "attachment; filename=cognistream_report.csv"
        }
    )


@app.get("/api/export/pdf")
def export_pdf():

    pdf_data = create_pdf_report()

    return StreamingResponse(
        pdf_data,
        media_type="application/pdf",
        headers={
            "Content-Disposition":
            "attachment; filename=cognistream_report.pdf"
        }
    )