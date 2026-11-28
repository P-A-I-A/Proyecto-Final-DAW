"""WSGI config para despliegue en PythonAnywhere."""
import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fixmante.settings')
application = get_wsgi_application()
