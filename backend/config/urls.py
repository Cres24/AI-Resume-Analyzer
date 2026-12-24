
from django.contrib import admin
from django.urls import path, include

from django.conf import settings
from django.conf.urls.static import static
from django.http import JsonResponse


def home(request):
    return JsonResponse({
        "message": "AI Resume Analyzer API is running!",
        "status": "success",
        "authentication": "/api/auth/",
        "available_endpoints": {
            "register": "/api/auth/register/",
            "login": "/api/auth/login/",
            "refresh_token": "/api/auth/token/refresh/",
            "logout": "/api/auth/logout/",
            "profile": "/api/auth/me/",
            "resumes": "/api/resumes/",
            "jobs": "/api/jobs/",
            "analyses": "/api/analyses/"
        }
    })


urlpatterns = [
    path("", home, name="home"),
    path("admin/", admin.site.urls),

    # Authentication URLs
    path("api/auth/", include("accounts.urls")),

    # Application URLs
    path("api/", include("resumes.urls")),
    path("api/", include("jobs.urls")),
    path("api/", include("analysis.urls")),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
