# ============================================================
# app_name / views.py
# ============================================================
# VIEWSET = a class that already implements the common CRUD actions:
#
#   list     → GET    /api/countries/          (all records)
#   create   → POST   /api/countries/          (create new)
#   retrieve → GET    /api/countries/1/        (one record)
#   update   → PUT    /api/countries/1/        (full update)
#   partial_update → PATCH /api/countries/1/   (partial update)
#   destroy  → DELETE /api/countries/1/        (delete)
#
# ModelViewSet gives you ALL of the above for free.
# You only need to tell it:
#   - which queryset (the data source)
#   - which serializer (how to convert to/from JSON)
#
# This is the cleanest and most professional way to write
# REST APIs in Django. 20+ years of experience recommend it.
# ============================================================

from rest_framework import viewsets
from .models import Country, City, Subject1, Marks
from .serializers import (
    CountrySerializer,
    CitySerializer,
    Subject1Serializer,
    MarksSerializer,
)


class CountryViewSet(viewsets.ModelViewSet):
    """
    Full CRUD for Country.
    Endpoints will be:
      /api/countries/
      /api/countries/<id>/
    """
    queryset = Country.objects.all()
    serializer_class = CountrySerializer


class CityViewSet(viewsets.ModelViewSet):
    """
    Full CRUD for City.
    Because City has a ForeignKey to Country, when you create
    a city you must send a valid country id.
    """
    queryset = City.objects.select_related("country").all()
    # select_related reduces the number of SQL queries (performance tip)
    serializer_class = CitySerializer


class Subject1ViewSet(viewsets.ModelViewSet):
    queryset = Subject1.objects.all()
    serializer_class = Subject1Serializer


class MarksViewSet(viewsets.ModelViewSet):
    queryset = Marks.objects.all()
    serializer_class = MarksSerializer
