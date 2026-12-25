import base64
from backend.services.calendar_service import calendar_data
from backend.utils.pdf_document import make_pdf


def export_pdf(uid, daily, days):
    if days not in (7, 30):
        raise ValueError("Choose a 7-day or 30-day plan.")
    events = calendar_data(uid, daily, days)
    lines = ["EduAdapt study plan", f"Period: next {days} days", "Projected tasks may change as you study.", ""]
    previous = None
    for event in events:
        if event["date"] != previous:
            previous = event["date"]
            lines.extend(["", previous])
        lines.append(f"[{'x' if event['done'] else ' '}] {event['subject']} - {event['topic']} "
                     f"({event['minutes']} min){' (projected)' if event.get('projected') else ''}")
    if not events:
        lines.append("No study tasks in this period.")
    return {"filename": f"eduadapt-{days}-days.pdf", "pdf": base64.b64encode(make_pdf(lines)).decode("ascii")}
