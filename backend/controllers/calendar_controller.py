import datetime as dt
from backend.utils.validation import integer
from backend.services.calendar_service import calendar_data
from backend.services.pdf_service import export_pdf




def handle(action, data, user=None, token=''):
    uid = user['id'] if user else None
    if action in ('calendar',):
        return {'events': calendar_data(uid, user['daily_minutes'], integer(data.get('days', 30), 1, 30))}
        return {'ok': True}
    if action in ('pdf',):
        return export_pdf(uid, user['daily_minutes'], integer(data.get('days'), 1, 30))
        return {'ok': True}
    raise ValueError('Unknown action.')
