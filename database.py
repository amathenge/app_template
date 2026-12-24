from flask import g, current_app, session
import sqlite3
import math, random
from datetime import timedelta

otp_length = 6  # digits in the OTP
otp_wait = 3    # otp_wait in minutes

# get the database connection during a request
def get_db():
    if not hasattr(g, 'data_db'):
        g.data_db = sqlite3.connect(current_app.config['DATABASE_FILE'])
        g.data_db.row_factory = sqlite3.Row

    return g.data_db

# close the database nicely when the request ends
def close_db(error=None):
    db = g.pop('data_db', None)
    if db:
        db.close()

# register the function to be called when the request is terminating
def init_db(app):
    app.teardown_appcontext(close_db)

def cursor_init(cur):
    cur.execute('PRAGMA journal_mode=WAL;')
    cur.execute('PRAGMA synchronous=NORMAL;')

def onetime():
    digits = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9)
    output = ""
    for digit in range(otp_length):
        index = math.floor(random.random() * 10)
        output += str(digits[index])

    return output

def otp_check(send_time, receive_time):
    # time are date objects from the calling function.
    diff = receive_time - send_time
    diff = diff.total_seconds() / timedelta(minutes=1).total_seconds()
    diff = math.floor(diff)
    if diff >= otp_wait:
        return False
    
    return True


def logger(message):
    db = get_db()
    cur = db.cursor()
    cursor_init(cur)
    if 'user' in session:
        user = int(session['user']['id'])
    else:
        user = 0
    sql = 'insert into log (user, log) values (?, ?)'
    cur.execute(sql,(user, message))
    db.commit()