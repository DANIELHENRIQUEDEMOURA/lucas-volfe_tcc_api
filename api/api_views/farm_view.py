from rest_framework import viewsets, generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from api.models import Farm
from api.serializer import FarmSerializer


class FarmsViewSet(viewsets.ModelViewSet):
    permission_classes = (IsAuthenticated,)
    queryset = Farm.objects.all()
    serializer_class = FarmSerializer


class FarmSearchByNameViewSet(viewsets.ModelViewSet):
    permission_classes = (IsAuthenticated,)
    serializer_class = FarmSerializer

    def get_queryset(self):
        return Farm.objects.filter(name__icontains=self.request.GET.get('searchTerm', ''))
