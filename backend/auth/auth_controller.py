import datetime as dt
from backend.database.query import literal, sql, rows
from backend.utils.validation import label
from backend.auth.password_handler import password_hash, verify
from backend.auth.auth_service import login_token
#comment



def handle(action, data, user=None, token=''):
    uid = user['id'] if user else None
    if action in ('register',):
        name = label(data.get('name'), 100)
        email = label(data.get('email'), 190).lower()
        password = str(data.get('password', ''))
        if '@' not in email or len(password) < 8 or len(password) > 128:
            raise ValueError('Enter an email and a password of 8–128 characters.')
        if sql('SELECT id FROM users WHERE email=' + literal(email)):
            raise ValueError('Email already registered.')
        sql('INSERT INTO users(name,email,password_hash) VALUES(' + ','.join(map(literal, (name, email, password_hash(password)))) + ')')
        uid = int(sql('SELECT id FROM users WHERE email=' + literal(email)))
        return {'token': login_token(uid)}
        return {'ok': True}
    if action in ('login',):
        email = str(data.get('email', '')).strip().lower()
        found = rows('FROM users WHERE email=' + literal(email), {'id': 'id', 'hash': 'password_hash'})
        if not found or not verify(str(data.get('password', '')), found[0]['hash']):
            raise ValueError('Email or password is incorrect.')
        return {'token': login_token(found[0]['id'])}
        return {'ok': True}
    raise ValueError('Unknown action.')
