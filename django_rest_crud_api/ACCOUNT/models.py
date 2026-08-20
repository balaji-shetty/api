# ============================================================
# ACCOUNT / models.py
# ============================================================
# This app handles finance-related records.
# Even a small app should have clear models and good __str__.
# ============================================================

from django.db import models


class Finance(models.Model):
    """
    Finance head / title records.
    Note: original model was named 'finance' (lowercase).
    Python class names should be PascalCase (Finance).
    Django will still create the table correctly.
    """
    head_name = models.CharField(max_length=30)
    title = models.CharField(max_length=30)

    def __str__(self):
        return f"{self.head_name} - {self.title}"

    class Meta:
        verbose_name = "Finance Record"
        verbose_name_plural = "Finance Records"
        ordering = ["head_name"]
