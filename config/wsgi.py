"""
WSGI config for config project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.1/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

application = get_wsgi_application()


# Warm up the live machine-learning demo in the background as soon as the server starts,
# so the first visitor doesn't wait ~10 seconds for scikit-learn to load and the model to train.
def _warm_up_ml_demo():
    try:
        from portfolio.ml_demo import digits_model
        digits_model()
    except Exception:  # the demo is optional; never let it stop the site from starting
        pass


import threading  # noqa: E402

threading.Thread(target=_warm_up_ml_demo, daemon=True).start()
