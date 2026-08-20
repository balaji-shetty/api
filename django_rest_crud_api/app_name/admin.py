# ============================================================
# app_name / admin.py
# ============================================================
# Register models so they appear in the Django admin panel.
# The admin panel is excellent for quickly adding test data.
# ============================================================

from django.contrib import admin
from .models import Country, City, Subject1, Marks


@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ["id", "name"]
    search_fields = ["name"]


@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ["id", "name", "country", "population"]
    list_filter = ["country"]
    search_fields = ["name"]


@admin.register(Subject1)
class Subject1Admin(admin.ModelAdmin):
    list_display = ["id", "name", "subject", "email", "date", "status"]
    list_filter = ["status", "date"]
    search_fields = ["name", "subject", "email"]


@admin.register(Marks)
class MarksAdmin(admin.ModelAdmin):
    list_display = ["id", "subject", "marks"]
    search_fields = ["subject"]
