from django.conf import settings
from django.contrib import auth
from django.contrib.sessions.middleware import (
    SessionMiddleware as DjangoSessionMiddleware,
)


class SessionMiddleware(DjangoSessionMiddleware):
    """
    Middleware that provides ip and user_agent to the session store.
    """
    def process_request(self, request):
        session_key = request.COOKIES.get(settings.SESSION_COOKIE_NAME, None)
        request.session = self.SessionStore(
            ip=request.META.get('REMOTE_ADDR', ''),
            user_agent=request.META.get('HTTP_USER_AGENT', ''),
            session_key=session_key
        )

    def process_response(self, request, response):
        if not getattr(settings, 'SESSION_SAVE_ANONYMOUS', True):
            try:
                session = request.session
                modified = session.modified
                empty = session.is_empty()
            except AttributeError:
                return response
            if (
                (modified or settings.SESSION_SAVE_EVERY_REQUEST)
                and not empty
                and getattr(session, 'user_id', None) is None
            ):
                if session.session_key is None:
                    return response
                if not session.accessed:
                    session.get(auth.SESSION_KEY)
                if getattr(session, 'user_id', None) is None:
                    return response
        return super().process_response(request, response)
