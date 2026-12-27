def assess_risk(remaining, days, difficulty, focus):
    if not remaining:
        return "Low"
    if days is not None and (days <= 7 or remaining > max(1, days) * 120):
        return "High"
    if difficulty >= 4 or (days is not None and days <= 21) or focus < 60:
        return "Medium"
    return "Low"
