### App Templates

This package creates a template / skeleton base
for building a Python / Flask application using Jinja2
templates and Boostrap

To create the structure, look at the file

	v2_mkcpdir.py

Run:

	python v2_mkcpdir.py

The structure of the package should be:

/app/
  |
  +- __init__.py
  |
  +- config.py
  |
  +- cred.py
  |
  +- database.py
  |
  +- filters.py
  |
  +- templates / 
  |		|
  +		+- base.html
  |		|
  +		+- base_dt.html
  |		|
  +		+- utils.j2
  |
  +- home / 
  |		|
  |		+- __init__.py
  |		|
  |		+- routes.py
  |		|
  |		+- templates /
  |				|
  |				+- home /
  |					|
  |					+- formdata.html
  |					.
  |					.
  |
  +- auth /
  |
  |
