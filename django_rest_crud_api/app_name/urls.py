# ============================================================
# app_name / urls.py
# ============================================================
# ROUTER automatically generates the URL patterns for a ViewSet.
# DefaultRouter also adds a nice browsable API root page.
# ============================================================

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CountryViewSet, CityViewSet, Subject1ViewSet, MarksViewSet

# Create a router and register our viewsets with it.
router = DefaultRouter()
router.register(r"countries", CountryViewSet, basename="country")
router.register(r"cities", CityViewSet, basename="city")
router.register(r"subjects", Subject1ViewSet, basename="subject1")
router.register(r"marks", MarksViewSet, basename="marks")

# The API URLs are now determined automatically by the router.
urlpatterns = [
    path("", include(router.urls)),
]
