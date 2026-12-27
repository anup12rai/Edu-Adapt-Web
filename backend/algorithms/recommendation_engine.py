def recommend(risk, remaining):
    if not remaining:
        return "All topics are complete. Review briefly."
    if risk == "High":
        return "This subject needs more focus. Prioritize its upcoming topics."
    if risk == "Medium":
        return "Schedule a focused block for difficult or under-studied topics."
    return "Maintain your study routine and review regularly."
