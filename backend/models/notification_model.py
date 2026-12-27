import datetime as dt


def deadline_reminders(subjects, analysis, day):
    result = []
    for subject, stats in zip(subjects, analysis):
        deadline = subject["deadline"]
        if deadline and stats["remaining"] and (dt.date.fromisoformat(deadline) - day).days <= 7:
            result.append({"message": subject["name"] + " has unfinished work.", "deadline": deadline})
    return result
