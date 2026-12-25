import datetime as dt
from backend.services.analytics_service import dashboard




def handle(action, data, user=None, token=''):
    uid = user['id'] if user else None
    if action == 'analytics':
        return {'analysis': dashboard(uid)['analysis']}
        return {'ok': True}
    raise ValueError('Unknown action.')
