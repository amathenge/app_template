import os
from datetime import datetime
import shutil

newdir = datetime.now().strftime('%d%b%Y').upper()
# print(now)
workingdir = '/Users/tony/src/python/coding_pages/'
app_template = workingdir+'/app_template/'

# app
app_init = 'app__init__.py'
db_py = 'database.py'
db_data = 'data.db'
tables = 'tables.sql'
cred = 'cred.py'
config = 'config.py'
sms = 'sms.py'
filters = 'filters.py'
wsgi = 'wsgi.py'

# app/templates
macrotemplate = 'utils.j2'
basetemplate = 'base.html'
datatemplate = 'base_dt.html'

# auth blueprint
auth_init = 'auth__init__.py'
auth_routes = 'auth_routes.py'
auth_login = 'auth_login.html'
auth_otp = 'auth_otp.html'
auth_base = 'auth_base.html'

# home blueprint
home_init = 'home__init__.py'
home_routes = 'home_routes.py'
home_index = 'home_index.html'
home_formsample = 'home_formsample.html'
home_formdata = 'home_formdata.html'
home_postresult = 'home_postresult.html'

counter = 1
done = False
loopcounter = 0
while not done:
    if os.path.exists(workingdir+newdir+'.'+str(counter)):
        counter += 1
    else:
        done = True
    loopcounter += 1
    if loopcounter > 10:
        break

if done:
    dirtomake = workingdir+newdir+'.'+str(counter)
    os.makedirs(dirtomake)
    print(f"created directory {dirtomake}")
    appdir = dirtomake + '/app'
    os.makedirs(appdir)
    print(f"created directory {appdir}")
    templatedir = appdir + '/templates'
    os.makedirs(templatedir)
    print(f"created directory {templatedir}")
    # copy wsgi in base folder
    shutil.copyfile(app_template+wsgi, dirtomake+'/'+wsgi)
    # copy app stuff
    shutil.copyfile(app_template+app_init, appdir+'/__init__.py')
    shutil.copyfile(app_template+config, appdir+'/'+config)
    shutil.copyfile(app_template+cred, appdir+'/'+cred)
    shutil.copyfile(app_template+tables, appdir+'/'+tables)
    shutil.copyfile(app_template+db_py, appdir+'/'+db_py)
    shutil.copyfile(app_template+db_data, appdir+'/'+db_data)
    shutil.copyfile(app_template+sms, appdir+'/'+sms)
    shutil.copyfile(app_template+filters, appdir+'/'+filters)
    print('{dirtomake}/app - files copied')
    # app / templates
    shutil.copyfile(app_template+basetemplate, templatedir+'/'+basetemplate)
    shutil.copyfile(app_template+datatemplate, templatedir+'/'+datatemplate)
    shutil.copyfile(app_template+macrotemplate, templatedir+'/'+macrotemplate)
    print('{dirtomake}/app/templates - files copied')

    # make folders for blueprints
    os.makedirs(appdir + '/auth')
    shutil.copyfile(app_template+auth_init, appdir+'/auth/__init__.py')
    shutil.copyfile(app_template+auth_routes, appdir+'/auth/routes.py')
    print(f'{appdir}/auth - files copied')
    os.makedirs(appdir + '/auth/templates')
    os.makedirs(appdir + '/auth/templates/auth')
    shutil.copyfile(app_template+auth_base, appdir+'/auth/templates/auth/base.html')
    shutil.copyfile(app_template+auth_login, appdir+'/auth/templates/auth/login.html')
    shutil.copyfile(app_template+auth_otp, appdir+'/auth/templates/auth/otp.html')
    print(f'{dirtomake}/app/auth/templates/auth - files copied')

    os.makedirs(appdir + '/home')
    shutil.copyfile(app_template+home_init, appdir+'/home/__init__.py')
    shutil.copyfile(app_template+home_routes, appdir+'/home/routes.py')
    print(f'{appdir}/home - files copied')
    os.makedirs(appdir + '/home/templates')
    os.makedirs(appdir + '/home/templates/home')
    shutil.copyfile(app_template+home_index, appdir+'/home/templates/home/index.html')
    shutil.copyfile(app_template+home_formsample, appdir+'/home/templates/home/formsample.html')
    shutil.copyfile(app_template+home_formdata, appdir+'/home/templates/home/formdata.html')
    shutil.copyfile(app_template+home_postresult, appdir+'/home/templates/home/postresult.html')
    print(f'{appdir}/home/templates/home - files copied')

    print(f"Created template folders for the blueprints")
    # tiny file to jump to the coding pages.
    f = open('to_code.sh', 'w')
    f.write('#!/bin/sh\n\n')
    f.write(f'cd {dirtomake}\n')
    f.close()
else:
    print("didn't make the folder... please check")


