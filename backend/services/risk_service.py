from backend.algorithms.risk_prediction import assess_risk


def subject_risk(remaining, days, difficulty, focus_minutes):
    return assess_risk(remaining, days, difficulty, focus_minutes)
