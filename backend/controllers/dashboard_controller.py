from backend.services.analytics_service import dashboard


def handle(user, academic):
    return dashboard(user, academic)
