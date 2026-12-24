from flask import render_template, request, redirect, url_for, session
from . import bp_auth
from app.cred import secret_key, hashpass, checkpass
from app.database import get_db, cursor_init, onetime, otp_check, logger
import pyotp
from datetime import datetime
from app.sms import sendSMS

DEBUGGING = True
TESTING = False # show the testing hint for for password

@bp_auth.route("/login", methods=["GET", "POST"])
def login():
    if "user" in session:
        del session["user"]

    # while debugging app... create a dummy user and use that.
    if DEBUGGING:
        # the user/pass is 'system@debug.net' / 'debug'
        user = {
            "id": 1,
            "email": 'system@debug.net',
            "firstname": 'system',
            "middlename": 'l.',
            "surname": 'debug',
            "phone": '0700123456',
            "create_date": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            "otp": 123456
        }

        session["user"] = user
        session.modified = True
        logger(f"user={user['email']}, debug=True")
        return redirect(url_for("bp_home.index"))

    message = None
    if TESTING:
        message = 'cred: system@debug.net / debug'

    if request.method == "POST":
        email = request.form["email"]
        # password = request.form["password"]

        db = get_db()
        cur = db.cursor()
        sql = """
            select id, email, firstname, middlename, surname, phone, password, create_date
            from users where email = ?
        """
        cur.execute(sql, (email,))
        data = cur.fetchone()
        if data is None:
            logger(f"email={email} failed login")
            message = "Invalid email or password"
            return render_template("auth/login.html", message=message)
        
        # if not checkpass(data["password"], password):
        #     message = "Invalid email or password"
        #     return render_template("auth/login.html", message=message)

        # valid user - send them an OTP
        user = {
            "id": data["id"],
            "email": data["email"],
            "firstname": data["firstname"],
            "middlename": data["middlename"],
            "surname": data["surname"],
            "phone": data["phone"],
            "create_date": data["create_date"],
            "otp": None
        }

        session["user"] = user
        session.modified = True

        logger(f"email={email} OK")

        if TESTING:
            session['user']['otp'] = 123456
            session.modified = True
            return redirect(url_for("bp_home.index"))

        otp = onetime()
        sql = 'update otp set valid = 0 where userid = ?'
        cur.execute(sql, (user['id'],))
        db.commit()
        now = datetime.now()
        sql = 'insert into otp (userid, otp, otp_time, valid) values (?, ?, ?, ?)'
        cur.execute(sql, (user['id'], otp, now, 1))
        db.commit()
        message = f"Attendance App: enter the following OTP to login {otp}"
        sendSMS(message, user['phone'])
        logger(f"OTP sent: {otp}")
        return redirect(url_for('bp_auth.checksmsotp'))

        # for Google Auth
        # return redirect(url_for("bp_auth.checkotp"))
    
    return render_template("auth/login.html", message=message)

#
# this is using Google Authenticator
#
# @bp_auth.route("/checkotp", methods=["GET", "POST"])
# def checkotp():
#     if "user" not in session:
#         return redirect(url_for("bp_auth.login"))
    
#     message = None
#     if request.method == "POST":
#         otp = request.form["otp"]
#         totp = pyotp.TOTP(secret_key)
#         if not totp.verify(otp):
#             message = "Invalid token. Try again"
#             return render_template("auth/otp.html", message=message)
        
#         session["user"]["otp"] = otp
#         session.modified = True
#         return redirect(url_for("bp_home.index"))
    
#     return render_template("auth/otp.html", message=message)

#
# this is using an SMS token
#
@bp_auth.route('/checksmsotp', methods=['GET', 'POST'])
def checksmsotp():
    if "user" not in session:
        return redirect(url_for("bp_auth.login"))

    now = datetime.now()
    now_string = now.strftime('%d%b%Y %H:%M:%S').upper()
    message = None
    if request.method == "POST":
        otp = request.form['otp']
        userid = session['user']['id']
        db = get_db()
        cur = db.cursor()
        cursor_init(cur)
        sql = 'select id, userid, userid, otp, otp_time, valid from otp where userid = ? and otp = ? and valid = 1'
        cur.execute(sql, [userid, otp])
        data = cur.fetchone()
        if data is None:
            # otp failed
            logger(f"Failed OTP auth. user id={userid}")
            message = "Invalid OTP - try again"
        else:
            # remove the milliseconds from the datetime stored in the database
            send_time = data['otp_time']
            ms_offset = send_time.rfind('.')
            send_time = send_time[:ms_offset]
            otp_time = datetime.strptime(send_time, '%Y-%m-%d %H:%M:%S')
            if otp_check(otp_time, now):
                sql = 'update users set lastlogin = ? where id = ?'
                cur.execute(sql, (now, userid))
                db.commit()
                # invalidate otp
                sql = 'update otp set valid = 0 where userid = ?'
                cur.execute(sql, (userid,))
                db.commit()
                session['user']['otp'] = otp
                session['modified'] = True
                logger(f"OTP OK. user id={userid}")
                return redirect(url_for('bp_home.index'))
            else:
                logger(f"OTP tiemout. user id={userid}")
                message = 'Timeout... try again'

    return render_template('auth/otp.html', message=message)


@bp_auth.route("/logout")
def logout():
    if "user" in session:
        del session["user"]

    return redirect(url_for("bp_auth.login"))

