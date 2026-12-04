"""WSGI config for the uMap project and Vercel's Python runtime."""

import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "umap.settings")

from django.conf import settings
from django.core.exceptions import ImproperlyConfigured
from django.core.wsgi import get_wsgi_application


if os.environ.get("VERCEL"):
    # These are external infrastructure, not Vercel service bindings. Fail clearly
    # rather than silently trying the localhost defaults from development settings.
    if not os.environ.get("DATABASE_URL"):
        raise ImproperlyConfigured("Set DATABASE_URL to a managed PostGIS database.")
    if not settings.SECRET_KEY:
        raise ImproperlyConfigured("Set SECRET_KEY in the Vercel project environment.")
    if settings.REALTIME_ENABLED and not os.environ.get("REDIS_URL"):
        raise ImproperlyConfigured(
            "Set REDIS_URL to a managed Redis-compatible service when realtime is enabled."
        )

application = get_wsgi_application()

if os.environ.get("VERCEL"):
    from whitenoise import WhiteNoise

    application = WhiteNoise(
        application,
        root=settings.STATIC_ROOT,
        prefix=settings.STATIC_URL,
    )
