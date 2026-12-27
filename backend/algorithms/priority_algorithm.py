def priority_score(subject, topic, days, recent_focus, completion_rate):
    urgency = 12 / max(1, days + 1) if days < 30 else 0
    return (2 * subject["priority"] + subject["difficulty"] + topic["weight"] + urgency
            + (2 if recent_focus < 60 else 0) + 2 * (1 - completion_rate))
