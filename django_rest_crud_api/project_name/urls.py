# ============================================================
# project_name / urls.py   (ROOT URL configuration)
# ============================================================
# This is the main "traffic controller".
# Every request first arrives here.
# We include the routers from each app under the /api/ prefix.
# ============================================================

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Django admin panel (http://127.0.0.1:8000/admin/)
    path("admin/", admin.site.urls),

    # REST Framework login / logout for the browsable API
    path("api-auth/", include("rest_framework.urls")),

    # Our application APIs
    # All endpoints live under /api/
    path("api/", include("app_name.urls")),      # countries, cities, subjects, marks
    path("api/", include("ACCOUNT.urls")),       # finances
    path("api/", include("LIBRARY.urls")),       # books
]
