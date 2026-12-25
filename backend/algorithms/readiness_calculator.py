import math


def estimate(target, grades, coverage):
    """Illustrative normal model using recorded grade points and topic coverage."""
    if not grades:
        return {"available": False, "message": "Record practice grade points before estimating a GPA."}
    weight = sum(g["credits"] for g in grades)
    average = sum(g["grade"] * g["credits"] for g in grades) / weight
    predicted = max(0, min(4, average - 0.5 * (1 - coverage)))
    spread = 0.25 + 0.5 * (1 - coverage)
    chance = 50 * (1 + math.erf((predicted - target) / (spread * math.sqrt(2))))
    return {"available": True, "predicted": round(predicted, 2), "chance": round(chance),
            "message": "Illustrative estimate from practice grade points and topic coverage. It is not a validated probability."}
