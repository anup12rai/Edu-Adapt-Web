import base64
from backend.utils.pdf_document import make_pdf
from backend.utils import number, ApiError


def handle(action, data, planner):
    days = number(data.get("days", 30), "Days", 1, 30)
    events = planner.calendar(days)
    if action == "calendar":
        return {"events": events}
    if days not in (7, 30):
        raise ApiError("Choose a 7-day or 30-day PDF.")
    lines = [f"EduAdapt - next {days} days", "Projected blocks may change as you study.", ""]
    previous = None
    for event in events:
        if event["date"] != previous:
            previous = event["date"]
            lines.extend(["", previous])
        lines.append(f"[{'x' if event['done'] else ' '}] {event['subject']} - {event['topic']} ({event['minutes']} min)")
    if not events:
        lines.append("No study blocks in this period.")
    return {"filename": f"eduadapt-{days}-days.pdf", "pdf": base64.b64encode(make_pdf(lines)).decode("ascii")}
