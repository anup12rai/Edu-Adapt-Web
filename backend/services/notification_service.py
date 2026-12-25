from backend.models.notification_model import upcoming_deadlines


def notifications(uid):
    return [{"subject_id": s["id"], "message": s["name"] + " has unfinished work.",
             "deadline": s["deadline"]} for s in upcoming_deadlines(uid)]
