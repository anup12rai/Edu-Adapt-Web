from backend.models.notification_model import deadline_reminders
from backend.utils import today


def notifications(subjects, analysis):
    return deadline_reminders(subjects, analysis, today())
