# ============================================================
# ACCOUNT / views.py
# ============================================================

from rest_framework import viewsets
from .models import Finance
from .serializers import FinanceSerializer


class FinanceViewSet(viewsets.ModelViewSet):
    """
    Full CRUD for Finance records.
    Endpoints:
      /api/finances/
      /api/finances/<id>/
    """
    queryset = Finance.objects.all()
    serializer_class = FinanceSerializer
