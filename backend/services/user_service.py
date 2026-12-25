import datetime as dt
from backend.database.query import literal, sql
from backend.utils.validation import integer, label
from backend.services.profile_service import delete_account
from backend.models.user_model import update_profile




def handle(action, data, user=None, token=''):
    uid = user['id'] if user else None
    if action in ('logout',):
        sql('DELETE FROM logins WHERE token=' + literal(token))
        return {'ok': True}
    if action in ('profile',):
        name = label(data.get('name'), 100)
        daily = integer(data.get('daily_minutes'), 15, 720)
        update_profile(uid, name, daily)
        return {'ok': True}
    if action in ('delete_account',):
        delete_account(uid, data.get('password', ''))
        return {'ok': True}
    raise ValueError('Unknown action.')
