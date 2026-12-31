import csv
import io

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

from backend.app.services.json_storage import read_json


def create_csv_report():

    events = read_json("events.json")

    output = io.StringIO()

    writer = csv.writer(output)

    writer.writerow([
        "Event ID",
        "Developer",
        "Event Type",
        "Application",
        "Timestamp",
        "Duration Minutes"
    ])

    for event in events:
        writer.writerow([
            event.get("event_id"),
            event.get("developer"),
            event.get("event_type"),
            event.get("application"),
            event.get("timestamp"),
            event.get("duration_minutes")
        ])

    return output.getvalue()


def create_pdf_report():

    events = read_json("events.json")
    commits = read_json("commits.json")
    messages = read_json("messages.json")

    output = io.BytesIO()

    pdf = canvas.Canvas(output, pagesize=A4)

    width, height = A4

    y = height - 60

    pdf.setFont("Helvetica-Bold", 20)
    pdf.drawString(50, y, "CogniStream Productivity Report")

    y -= 40

    pdf.setFont("Helvetica", 11)

    pdf.drawString(50, y, f"Total Activities: {len(events)}")
    y -= 22

    pdf.drawString(50, y, f"Total Commits: {len(commits)}")
    y -= 22

    pdf.drawString(50, y, f"Total Messages: {len(messages)}")
    y -= 40

    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(50, y, "Activity Details")

    y -= 25

    pdf.setFont("Helvetica", 9)

    for event in events:

        line = (
            f"{event.get('event_type', '')} | "
            f"{event.get('application', '')} | "
            f"{event.get('duration_minutes', 0)} minutes"
        )

        if y < 60:
            pdf.showPage()
            y = height - 60
            pdf.setFont("Helvetica", 9)

        pdf.drawString(50, y, line)

        y -= 18

    pdf.save()

    output.seek(0)

    return output