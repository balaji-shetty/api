# ============================================================
# app_name / models.py
# ============================================================
# A MODEL = a Python class that represents a database table.
# Django's ORM (Object-Relational Mapper) turns this class into
# a real SQL table when you run: python manage.py makemigrations
# and then: python manage.py migrate
#
# Each attribute of the class becomes a COLUMN in the table.
# Each instance of the class becomes a ROW in the table.
# ============================================================

from django.db import models


class Country(models.Model):
    """
    Simple table: stores names of countries.
    Primary key 'id' is automatically added by Django.
    """
    # CharField = text column with a maximum length
    name = models.CharField(max_length=30)

    def __str__(self):
        # This is what you see in the Django admin and in the shell.
        # Always write a helpful __str__ method!
        return self.name

    class Meta:
        # Meta options control how the model behaves
        verbose_name_plural = "Countries"  # otherwise admin shows "Countrys"
        ordering = ["name"]                # default sort order


class City(models.Model):
    """
    Cities belong to a Country (one-to-many relationship).
    ForeignKey creates a link: many cities → one country.
    on_delete=models.CASCADE means:
        if a Country is deleted, all its Cities are also deleted.
    """
    name = models.CharField(max_length=30)
    country = models.ForeignKey(
        Country,
        on_delete=models.CASCADE,
        related_name="cities"   # allows: country.cities.all()
    )
    population = models.PositiveIntegerField()  # only >= 0 numbers

    def __str__(self):
        return f"{self.name} ({self.country.name})"

    class Meta:
        verbose_name_plural = "Cities"
        ordering = ["name"]


class Subject1(models.Model):
    """
    Example model with several common field types.
    """
    name = models.CharField(max_length=30)
    subject = models.CharField(max_length=30)
    email = models.EmailField()          # validates email format
    date = models.DateField()            # stores only date (YYYY-MM-DD)
    status = models.BooleanField()       # True / False

    def __str__(self):
        return f"{self.name} - {self.subject}"

    class Meta:
        verbose_name = "Subject Record"
        verbose_name_plural = "Subject Records"
        ordering = ["-date"]             # newest first


class Marks(models.Model):
    """
    Simple marks table.
    """
    subject = models.CharField(max_length=30)
    marks = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.subject}: {self.marks}"

    class Meta:
        verbose_name_plural = "Marks"
        ordering = ["subject"]
