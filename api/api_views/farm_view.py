from rest_framework import viewsets, generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from api.models import Farm
from api.serializer import FarmSerializer


class FarmsViewSet(viewsets.ModelViewSet):
    """Exibindo propriedades"""
    queryset = Farm.objects.all()
    serializer_class = FarmSerializer
    # Autenticação
    # authentication_classes = [BasicAuthentication]
    # permission_classes = [IsAuthenticated]


class FarmSearchByNameViewSet(viewsets.ModelViewSet):
    serializer_class = FarmSerializer

    def get_queryset(self):
        queryset = Farm.objects.filter(name__icontains=self.request.GET.get('searchTerm', ''))
        return queryset
