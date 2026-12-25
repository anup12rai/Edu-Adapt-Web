import datetime as dt
from backend.database.query import literal, sql
from backend.utils.validation import integer, label, date_value
from backend.models.subject_model import owned_subject
from backend.services.catalog_service import import_semester




def handle(action, data, user=None, token=''):
    uid = user['id'] if user else None
    if action in ('subject_add', 'subject_edit'):
        name = label(data.get('name'))
        priority = integer(data.get('priority'), 1, 5)
        difficulty = integer(data.get('difficulty'), 1, 5)
        deadline = literal(date_value(data.get('deadline')))
        credits = integer(data['credits'], 1, 30) if data.get('credits') else 'NULL'
        if action == 'subject_add':
            sql(f'INSERT INTO subjects(user_id,name,priority,difficulty,deadline,credits) VALUES({uid},{literal(name)},{priority},{difficulty},{deadline},{credits})')
        else:
            sid = owned_subject(uid, data.get('id'))
            sql(f'UPDATE subjects SET name={literal(name)},priority={priority},difficulty={difficulty},deadline={deadline},credits={credits} WHERE id={sid}')
        return {'ok': True}
    if action in ('subject_delete',):
        sid = owned_subject(uid, data.get('id'))
        sql(f'DELETE FROM subjects WHERE id={sid}')
        return {'ok': True}
    if action in ('unit_add',):
        sid = owned_subject(uid, data.get('subject_id'))
        sql(f"INSERT INTO units(subject_id,name) VALUES({sid},{literal(label(data.get('name')))})")
        return {'ok': True}
    if action in ('topic_add',):
        nid = integer(data.get('unit_id'), 1, 2147483647)
        if not sql(f'SELECT n.id FROM units n JOIN subjects s ON s.id=n.subject_id WHERE n.id={nid} AND s.user_id={uid}'):
            raise ValueError('Unit not found.')
        name = literal(label(data.get('name'), 160))
        minutes = integer(data.get('minutes'), 5, 600)
        weight = integer(data.get('weight'), 1, 5)
        sql(f'INSERT INTO topics(unit_id,name,minutes,weight) VALUES({nid},{name},{minutes},{weight})')
        return {'ok': True}
    if action in ('unit_edit', 'unit_delete'):
        nid = integer(data.get('id'), 1, 2147483647)
        if not sql(f'SELECT n.id FROM units n JOIN subjects s ON s.id=n.subject_id WHERE n.id={nid} AND s.user_id={uid}'):
            raise ValueError('Unit not found.')
        if action == 'unit_edit':
            sql(f"UPDATE units SET name={literal(label(data.get('name')))} WHERE id={nid}")
        else:
            sql(f'DELETE FROM units WHERE id={nid}')
        return {'ok': True}
    if action in ('topic_edit', 'topic_delete'):
        tid = integer(data.get('id'), 1, 2147483647)
        if not sql(f'SELECT t.id FROM topics t JOIN units n ON n.id=t.unit_id JOIN subjects s ON s.id=n.subject_id WHERE t.id={tid} AND s.user_id={uid}'):
            raise ValueError('Topic not found.')
        if action == 'topic_edit':
            name = literal(label(data.get('name'), 160))
            minutes = integer(data.get('minutes'), 5, 600)
            weight = integer(data.get('weight'), 1, 5)
            sql(f'UPDATE topics SET name={name},minutes={minutes},weight={weight} WHERE id={tid}')
            sql(f'DELETE FROM tasks WHERE topic_id={tid}')
        else:
            sql(f'DELETE FROM topics WHERE id={tid}')
        return {'ok': True}
    if action in ('import',):
        import_semester(uid)
        return {'ok': True}
    raise ValueError('Unknown action.')
