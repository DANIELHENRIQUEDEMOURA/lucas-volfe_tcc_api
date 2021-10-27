from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from api.models import Plot, Farm
from api.serializer import PlotSerializer, FarmSerializer


class PlotsViewSet(viewsets.ModelViewSet):
    permission_classes = (IsAuthenticated,)
    queryset = Plot.objects.all()
    serializer_class = PlotSerializer

    def create(self, request, *args, **kwargs):
        serializer = PlotSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(
            farm=Farm.objects.get(pk=request.data['farm']['id'])
        )
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        instance.farm = Farm.objects.get(pk=request.data['farm']['id'])
        serializer = PlotSerializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        serializer.update(instance, serializer.validated_data)
        return Response(serializer.data, status=status.HTTP_200_OK)


class PlotSearchByNameViewSet(viewsets.ModelViewSet):
    serializer_class = PlotSerializer

    def get_queryset(self):
        queryset = Plot.objects.filter(name__icontains=self.request.GET.get('searchTerm', ''))
        return queryset
