def recommend(risk, days, remaining):
    if not remaining:
        return "All topics are complete. Schedule a short review."
    if risk == "High":
        return "This subject needs more focus. Study its highest-priority topics before the deadline."
    if risk == "Medium":
        return "Give this subject a focused study block and review difficult topics."
    return "Keep a steady study routine and revisit completed topics."
