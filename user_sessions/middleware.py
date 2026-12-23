from django.conf import settings
from django.contrib.sessions.middleware import (
    SessionMiddleware as DjangoSessionMiddleware,
)


class SessionMiddleware(DjangoSessionMiddleware):
    """
    Middleware that provides ip and user_agent to the session store.
    """
    def process_request(self, request):
        session_key = request.COOKIES.get(settings.SESSION_COOKIE_NAME, None)
        ip = (
            request.META.get('REMOTE_ADDR', '')
            if getattr(settings, 'SESSION_TRACK_IP', True)
            else None
        )
        user_agent = (
            request.META.get('HTTP_USER_AGENT', '')
            if getattr(settings, 'SESSION_TRACK_BROWSER', True)
            else None
        )
        request.session = self.SessionStore(
            ip=ip,
            user_agent=user_agent,
            session_key=session_key
        )
