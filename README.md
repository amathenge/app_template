# App Templates

This package creates a template / skeleton base
for building a Python / Flask application using Jinja2
templates and Boostrap

## Important Note
You must change the **_path_** in the file `v2_mkcpdir.py` file to point to the developmen tfolder.

**To create the structure, look at the file**

`v2_mkcpdir.py`

**Run**:

`python v2_mkcpdir.py`

## The structure of the package should be:

| app | | |||
|-----|-|-|-|-|
||config.py||||
||cred.py||||
||database.py||||
||filters.py||||
||d|auth|||
|||_ _ init _ _.py|||
|||routes.py|||
||d|templates|||
||d||home||
|||||login.html|
|||||otp.html|
||d|home|||
|||_ _ init _ _.py|||
|||routes.py|||
||d|templates|||
||d||home||
|||||index.html|


