"""
WSGI config for tweet_app project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tweet_app.settings')

application = get_wsgi_application()
