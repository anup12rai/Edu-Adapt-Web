
import base64

from backend.utils.pdf_document import make_pdf
from backend.utils import number, ApiError


def handle(action, data, planner):
    """Handle calendar display and PDF export."""

    # Validate requested calendar period.
    days = number(
        data.get("days", 30),
        "Days",
        1,
        30
    )

    # Generate calendar events.
    events = planner.calendar(days)

    # Return calendar data to the frontend.
    if action == "calendar":
        return {
            "events": events
        }

    # Only allow 7-day or 30-day PDF exports.
    if action not in ("calendar_pdf", "calendar_export"):
        raise ApiError("Invalid calendar action.")

    if days not in (7, 30):
        raise ApiError("Choose a 7-day or 30-day PDF.")

    # Prepare PDF content.
    lines = [
        f"EduAdapt - next {days} days",
        "Projected blocks may change as you study.",
        ""
    ]

    previous = None

    for event in events:

        # Add a date heading when the date changes.
        if event["date"] != previous:
            previous = event["date"]
            lines.extend([
                "",
                previous
            ])

        # Add the study task.
        status = "x" if event.get("done") else " "

        lines.append(
            f"[{status}] {event['subject']} - "
            f"{event['topic']} ({event['minutes']} min)"
        )

    if not events:
        lines.append("No study blocks in this period.")

    # Generate PDF.
    pdf_bytes = make_pdf(lines)

    return {
        "filename": f"eduadapt-{days}-days.pdf",
        "pdf": base64.b64encode(pdf_bytes).decode("ascii")
    }
