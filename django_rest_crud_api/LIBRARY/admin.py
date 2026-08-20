from django.contrib import admin
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ["id", "book_name", "subject"]
    search_fields = ["book_name", "subject"]
