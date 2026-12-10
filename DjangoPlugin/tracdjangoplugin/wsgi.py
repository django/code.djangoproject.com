import os

import trac.web.main

application = trac.web.main.dispatch_request

import django

django.setup()

from .middlewares import DjangoDBManagementMiddleware

application = DjangoDBManagementMiddleware(application)

trac_dsn = os.getenv("SENTRY_DSN")
if trac_dsn:
    import sentry_sdk
    from sentry_sdk.integrations.wsgi import SentryWsgiMiddleware

    sentry_sdk.init(
        dsn=trac_dsn,
        # Set traces_sample_rate to 1.0 to capture 100%
        # of transactions for performance monitoring.
        # We recommend adjusting this value in production,
        traces_sample_rate=0.2,
    )
    application = SentryWsgiMiddleware(application)
