import datetime as dt
from backend.utils.validation import integer
from backend.services.simulation_service import simulate




def handle(action, data, user=None, token=''):
    uid = user['id'] if user else None
    if action in ('simulate',):
        return simulate(uid, integer(data.get('minutes'), 15, 720), integer(data.get('days'), 1, 365), float(data.get('gpa', 0)))
        return {'ok': True}
    raise ValueError('Unknown action.')
