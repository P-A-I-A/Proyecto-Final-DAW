import os
import sys

# WSGI PythonAnywhere
path = '/home/tu_usuario/fix-mante-sitio'
if path not in sys.path:
    sys.path.insert(0, path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'fixmante.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
