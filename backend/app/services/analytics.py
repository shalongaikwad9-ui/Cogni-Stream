
import pandas as pd
import polars as pl

from backend.app.services.json_storage import get_all_data


def get_productivity_analytics():

    data = get_all_data()

    events = data["events"]
    commits = data["commits"]
    messages = data["messages"]

    events_df = pd.DataFrame(events)
    commits_df = pd.DataFrame(commits)
    messages_df = pd.DataFrame(messages)

    # Coding duration
    coding_events = events_df[
        events_df["event_type"] == "coding"
    ]

    coding_minutes = int(
        coding_events["duration_minutes"].sum()
    )

    coding_hours = round(coding_minutes / 60, 2)

    # Meeting count
    meeting_count = int(
        (events_df["event_type"] == "meeting").sum()
    )

    # Message interruptions
    interruption_count = len(messages_df)

    # Commit count
    total_commits = len(commits_df)

    # Activity duration by event type
    activity_breakdown = (
        events_df.groupby("event_type")["duration_minutes"]
        .sum()
        .to_dict()
    )

    # Message distribution
    message_breakdown = (
        messages_df["message_type"]
        .value_counts()
        .to_dict()
    )

    # Total activity using Polars
    polars_df = pl.DataFrame(events)

    total_activity_minutes = int(
        polars_df.select(
            pl.col("duration_minutes").sum()
        ).item()
    )

    # Demo focus score
    focus_score = max(
        0,
        100 - (interruption_count * 5) - (meeting_count * 10)
    )

    if focus_score >= 75:
        cognitive_load = "Low"
    elif focus_score >= 40:
        cognitive_load = "Moderate"
    else:
        cognitive_load = "High"

    # Automatic developer insight
    if interruption_count >= 5:
        insight = "Many messages recorded. Consider reducing notification interruptions."
    elif coding_hours >= 3:
        insight = "Good amount of coding activity recorded."
    else:
        insight = "Try to maintain longer uninterrupted coding sessions."

    return {
        "total_events": len(events_df),
        "total_commits": total_commits,
        "coding_hours": coding_hours,
        "meeting_count": meeting_count,
        "interruptions": interruption_count,
        "total_activity_minutes": total_activity_minutes,
        "focus_score": focus_score,
        "cognitive_load": cognitive_load,
        "insight": insight,
        "activity_breakdown": activity_breakdown,
        "message_breakdown": message_breakdown
    }


if __name__ == "__main__":

    result = get_productivity_analytics()

    print("\nCOGNISTREAM PRODUCTIVITY ANALYTICS")
    print("----------------------------------")

    for key, value in result.items():
        print(f"{key}: {value}")
