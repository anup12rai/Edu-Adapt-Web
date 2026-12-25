import datetime as dt
from backend.database.query import literal, sql
from backend.utils.validation import label


TODAY = dt.date.today


def handle(action, data, user=None, token=''):
    uid = user['id'] if user else None
    if action in ('reflection',):
        week = (TODAY() - dt.timedelta(days=TODAY().weekday())).isoformat()
        note = literal(label(data.get('note'), 5000))
        sql(f'INSERT INTO reflections(user_id,week_start,note) VALUES({uid},{literal(week)},{note}) ON DUPLICATE KEY UPDATE note=VALUES(note)')
        return {'ok': True}
    raise ValueError('Unknown action.')
