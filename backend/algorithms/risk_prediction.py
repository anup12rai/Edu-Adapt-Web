def assess_risk(remaining, days, difficulty, focus_minutes):
    if remaining <= 0:
        return "Low"
    if days is not None and (days <= 7 or remaining > max(1, days) * 120):
        return "High"
    if difficulty >= 4 or (days is not None and days <= 21) or focus_minutes < 60:
        return "Medium"
    return "Low"
