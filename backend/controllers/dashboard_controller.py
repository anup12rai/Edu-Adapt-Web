from backend.services.analytics_service import dashboard

def handle(action, data, user=None, token=''):
    return {'user': user, **dashboard(user['id'])}
