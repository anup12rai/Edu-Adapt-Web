import datetime as dt
from backend.algorithms.adaptive_scheduler import plan




def handle(action, data, user=None, token=''):
    uid = user['id'] if user else None
    if action in ('generate',):
        plan(uid, user['daily_minutes'])
        return {'ok': True}
    raise ValueError('Unknown action.')
