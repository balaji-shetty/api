# ============================================================
# LIBRARY / models.py
# ============================================================
# Simple library / books catalogue.
# ============================================================

from django.db import models


class Book(models.Model):
    """
    Book catalogue entry.
    Original model was named 'books' (plural + lowercase).
    Best practice: singular PascalCase → Book
    """
    book_name = models.CharField(max_length=30)
    subject = models.CharField(max_length=30)

    def __str__(self):
        return f"{self.book_name} ({self.subject})"

    class Meta:
        verbose_name = "Book"
        verbose_name_plural = "Books"
        ordering = ["book_name"]
