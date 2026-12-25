import datetime as dt
from backend.database.query import sql
from backend.utils.validation import integer
from backend.models.subject_model import owned_subject
from backend.models.session_model import add_session




def handle(action, data, user=None, token=''):
    uid = user['id'] if user else None
    if action in ('topic_toggle',):
        tid = integer(data.get('id'), 1, 2147483647)
        done = integer(data.get('done'), 0, 1)
        sql(f'UPDATE topics t JOIN units n ON n.id=t.unit_id JOIN subjects s ON s.id=n.subject_id SET t.done={done} WHERE t.id={tid} AND s.user_id={uid}')
        sql(f'UPDATE tasks a JOIN topics t ON t.id=a.topic_id JOIN units n ON n.id=t.unit_id JOIN subjects s ON s.id=n.subject_id SET a.done={done} WHERE t.id={tid} AND s.user_id={uid}')
        return {'ok': True}
    if action in ('task_done',):
        tid = integer(data.get('id'), 1, 2147483647)
        sql(f'UPDATE tasks a JOIN topics t ON t.id=a.topic_id JOIN units n ON n.id=t.unit_id JOIN subjects s ON s.id=n.subject_id SET a.done=1 WHERE a.id={tid} AND s.user_id={uid}')
        sql('UPDATE topics t JOIN units n ON n.id=t.unit_id JOIN subjects s ON s.id=n.subject_id SET t.done=1 WHERE s.user_id=' + str(uid) + f' AND t.id IN (SELECT topic_id FROM tasks WHERE id={tid}) AND (SELECT COALESCE(SUM(a.minutes),0) FROM tasks a WHERE a.topic_id=t.id AND a.done=1)>=t.minutes')
        return {'ok': True}
    if action in ('session',):
        sid = owned_subject(uid, data.get('subject_id'))
        minutes = integer(data.get('minutes'), 1, 720)
        add_session(uid, sid, minutes)
        return {'ok': True}
    if action in ('assessment',):
        sid = owned_subject(uid, data.get('subject_id'))
        grade = float(data.get('grade', -1))
        if not 0 <= grade <= 4:
            raise ValueError('Grade points must be between 0 and 4.')
        sql(f'INSERT INTO assessments(user_id,subject_id,grade) VALUES({uid},{sid},{grade})')
        return {'ok': True}
    raise ValueError('Unknown action.')
