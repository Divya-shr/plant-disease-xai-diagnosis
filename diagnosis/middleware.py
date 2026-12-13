
import uuid

from .models import SiteVisit


class VisitorTrackingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)

        if (
            request.method == "GET"
            and not request.path.startswith(("/admin/", "/static/", "/media/"))
            and response.status_code < 400
        ):
            visitor_cookie = request.COOKIES.get("visitor_id")

            try:
                visitor_id = (
                    uuid.UUID(visitor_cookie)
                    if visitor_cookie
                    else uuid.uuid4()
                )
            except (ValueError, TypeError, AttributeError):
                visitor_id = uuid.uuid4()

            SiteVisit.objects.create(
                visitor_id=visitor_id,
                path=request.path[:255],
            )

            if not visitor_cookie:
                response.set_cookie(
                    "visitor_id",
                    str(visitor_id),
                    max_age=60 * 60 * 24 * 365,
                    httponly=True,
                    samesite="Lax",
                    secure=request.is_secure(),
                )

        return response
