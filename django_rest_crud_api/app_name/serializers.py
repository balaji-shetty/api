# ============================================================
# app_name / serializers.py
# ============================================================
# SERIALIZER = the translator between Python objects and JSON.
#
# When a client (browser / mobile / Postman) sends JSON data,
# the serializer:
#   1. Validates the data (required fields, correct types…)
#   2. Converts JSON → Python / model instance (deserialization)
#
# When Django returns data to the client:
#   3. Converts model instance → JSON (serialization)
#
# ModelSerializer is a shortcut that automatically creates
# fields based on your model. You almost never need to write
# fields by hand for simple CRUD.
# ============================================================

from rest_framework import serializers
from .models import Country, City, Subject1, Marks


class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        # "__all__" means include every field of the model
        fields = "__all__"
        # You could also list them explicitly:
        # fields = ["id", "name"]


class CitySerializer(serializers.ModelSerializer):
    # Optional: show the country name instead of just the ID
    # country_name = serializers.CharField(source="country.name", read_only=True)

    class Meta:
        model = City
        fields = "__all__"
        # When creating a City you send the country ID (integer)
        # e.g. {"name": "Mumbai", "country": 1, "population": 20000000}


class Subject1Serializer(serializers.ModelSerializer):
    class Meta:
        model = Subject1
        fields = "__all__"


class MarksSerializer(serializers.ModelSerializer):
    class Meta:
        model = Marks
        fields = "__all__"
