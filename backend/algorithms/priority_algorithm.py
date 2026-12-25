def priority_score(subject, topic, days_to_deadline, focus_minutes, completion_rate=1):
    urgency = 12 / max(1, days_to_deadline + 1) if days_to_deadline < 30 else 0
    attention = 2 if focus_minutes < 60 else 0
    return 2 * subject["priority"] + subject["difficulty"] + topic["weight"] + urgency + attention + 2 * (1 - completion_rate)
