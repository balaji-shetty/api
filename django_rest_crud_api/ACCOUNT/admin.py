from django.contrib import admin
from .models import Finance


@admin.register(Finance)
class FinanceAdmin(admin.ModelAdmin):
    list_display = ["id", "head_name", "title"]
    search_fields = ["head_name", "title"]
