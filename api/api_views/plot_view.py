from rest_framework import viewsets

from api.models import Plot
from api.serializer import PlotSerializer


class PlotsViewSet(viewsets.ModelViewSet):
    queryset = Plot.objects.all()
    serializer_class = PlotSerializer


class PlotSearchByNameViewSet(viewsets.ModelViewSet):
    serializer_class = PlotSerializer

    def get_queryset(self):
        queryset = Plot.objects.filter(name__icontains=self.request.GET.get('searchTerm', ''))
        return queryset
