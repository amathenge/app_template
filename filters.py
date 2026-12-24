''' This module defines security filters for jinja templates '''

__all__ = ["ADMIN", "HR_MANAGER", "DATA_MANAGER", "USER_MANAGER",
           "VIEW_ONLY", "to_date", "nl2br", "isadmin",
           "ishrmgr", "isdatamgr", "isusermgr", "hasauth",
           "isviewonly", "filters_init", "generate_csrf_token",
           "init_csrf"]
__author__ = "Andrew Mathenge"
__version__ = 0.1


# from app import app
from datetime import datetime
import secrets
from flask import abort, request, session
#
# the following are the roles
# 1 = admin (administrator, super user)
# 2 = hrmgr (human resources manager) can run reports - and extract/save and download reports
#     can also modify records (add and change attendance data)
# 3 = datamgr (data manager) can upload information into the system.
# 4 = usermgr (user manager) can manage the user table (add/remove users and assign privileges
#     except the super user privilege or data manager
#
# from .constants import *

ADMIN=1
HR_MANAGER=2
DATA_MANAGER=3
USER_MANAGER=4
VIEW_ONLY=5

def to_date(item, fmt):
    if isinstance(item, str):
        return datetime.strptime(item, '%Y-%m-%d').strftime(fmt)
    elif isinstance(item, datetime):
        return item.strftime(fmt)

    return item

def nl2br(item):
    if isinstance(item, str):
        return item.replace('\n','<br>')
    return item

def isadmin(item):
    if isinstance(item, tuple):
        return ADMIN in item
    return False

def ishrmgr(item):
    if isinstance(item, tuple):
        return HR_MANAGER in item
    return False

def isdatamgr(item):
    if isinstance(item, tuple):
        return DATA_MANAGER in item
    return False

def isusermgr(item):
    if isinstance(item, tuple):
        return USER_MANAGER in item
    return False

def isviewonly(item):
    if isinstance(item, tuple):
        return VIEW_ONLY in item
    return False

def hasauth(item, check):
    # "item" and "check" are lists. The correct authorization categories are in "check"
    # if an item in "item" corresponds to an item in "check" then return True
    # example item=(3,4) and check=(2,4) --> return True
    # example item=(2,4,5) and check=(3,6) --> return False
    # example item=(1,) and check=(2,3) --> return True (because 1=admin)
    if 1 in item:
        return True
    auth = False
    for element in item:
        if element in check:
            auth = True
    return auth

def filters_init(app):
    app.add_template_filter(to_date)
    app.add_template_filter(nl2br)
    app.add_template_filter(isadmin)
    app.add_template_filter(ishrmgr)
    app.add_template_filter(isdatamgr)
    app.add_template_filter(isusermgr)
    app.add_template_filter(hasauth)
    app.add_template_filter(isviewonly)


def generate_csrf_token():
    # Runs at render time when an active request & session exist
    if "_csrf_token" not in session:
        session["_csrf_token"] = secrets.token_hex(32)
    return session["_csrf_token"]

def init_csrf(app):
    # 1. Expose {{ csrf_token() }} to all Jinja2 templates and macros
    app.jinja_env.globals["csrf_token"] = generate_csrf_token

    # 2. Validate on all state-changing requests
    @app.before_request
    def check_csrf():
        if request.method in ("POST", "PUT", "PATCH", "DELETE"):
            session_token = session.get("_csrf_token")
            # Check standard form body first, fall back to header for fetch()/AJAX
            request_token = (
                request.form.get("csrf_token")
                or request.headers.get("X-CSRFToken")
            )

            if (
                not session_token
                or not request_token
                or not secrets.compare_digest(session_token, request_token)
            ):
                abort(400, description="Invalid or missing CSRF token.")

