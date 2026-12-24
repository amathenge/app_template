from . import bp_home
from flask import render_template, session, url_for, redirect, request
from app.database import logger

@bp_home.route("/")
def index():
    if "user" not in session or not session["user"]["otp"]:
        return redirect(url_for("bp_auth.login"))
    
    message = session["user"]["firstname"]
    message += "" if not session["user"]["middlename"] else " "+session["user"]["middlename"]
    message += " " + session["user"]["surname"]
    logger(f"User={session['user']['id']} - Redirect to db_home.index")
    return render_template("home/index.html", message=message)

@bp_home.route('/formsample', methods=['GET', 'POST'])
def formsample():
    if "user" not in session or not session["user"]["otp"]:
        return redirect(url_for("bp_auth.login"))

    # handle the post
    if request.method == 'POST':
        return_data = [{'key': 'mytext', 'value': request.form.get('mytext', '')}]
        return render_template('home/postresult.html', result=return_data, form='form sample')
    
    return render_template('home/formsample.html')

@bp_home.route('/formdata', methods=['GET', 'POST'])
def formdata():
    if "user" not in session or not session["user"]["otp"]:
        return redirect(url_for("bp_auth.login"))

    # handle the post
    if request.method == 'POST':
        return_data = []
        return_data.append({'key': 'fullname', 'value': request.form.get('fullname', '')})
        return_data.append({'key': 'age', 'value': request.form.get('age', '')})
        return_data.append({'key': 'email', 'value': request.form.get('email', '')})
        return_data.append({'key': 'password', 'value': request.form.get('password', '')})
        return_data.append({'key': 'phone', 'value': request.form.get('phone', '')})
        return_data.append({'key': 'newsletters', 'value': request.form.get('newsletters', 'No')})
        return_data.append({'key': 'survey', 'value': request.form.get('survey', 'No')})
        return_data.append({'key': 'size', 'value': request.form.get('size', '')})
        return_data.append({'key': 'destination', 'value': request.form.get('destination', '')})
        return_data.append({'key': 'notes', 'value': request.form.get('notes', '')})
        return render_template('home/postresult.html', result=return_data, form='form data')

    
    destinations = {1: 'London', 2: 'New York', 3: 'Nyeri', 4: 'Toronto', 5: 'Nairobi', 6: 'Dar es Salaam'}

    return render_template('home/formdata.html', destinations=destinations)
