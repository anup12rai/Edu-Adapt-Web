import math


def gpa_estimate(target, grades, coverage):
    if not grades:
        return {"available": False, "message": "Record practice grade points first."}
    average = sum(g["grade"] * g["credits"] for g in grades) / sum(g["credits"] for g in grades)
    predicted = max(0, min(4, average - .5 * (1 - coverage)))
    spread = .25 + .5 * (1 - coverage)
    chance = 50 * (1 + math.erf((predicted - target) / (spread * math.sqrt(2))))
    return {"available": True, "predicted": round(predicted, 2), "chance": round(chance),
            "message": "Illustrative estimate using practice grades and topic coverage. The chance is unvalidated."}
