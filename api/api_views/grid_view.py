from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q

from api.models import Grid, Plot
from api.serializer import Grid_Plot_Serializer, GridSerializer


class GridsViewSet(viewsets.ModelViewSet):
    permission_classes = (IsAuthenticated,)
    queryset = Grid.objects.all()
    serializer_class = GridSerializer

    def create(self, request, *args, **kwargs):
        serializer = GridSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(
            plot=Plot.objects.get(pk=request.data['plot']['id'])
        )
        return Response(serializer.data)

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        instance.plot = Plot.objects.get(pk=request.data['plot']['id'])
        serializer = GridSerializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        serializer.update(instance, serializer.validated_data)
        return Response(serializer.data, status=status.HTTP_200_OK)


class GridSearchByNameViewSet(viewsets.ModelViewSet):
    permission_classes = (IsAuthenticated,)
    serializer_class = Grid_Plot_Serializer

    def get_queryset(self):
        term = self.request.GET.get('searchTerm', '')
        prefetch = Plot.objects.filter(identifier__icontains=term)
        queryset = Grid.objects.filter(Q(identifier__icontains=term)
                    | Q(area_hectare__icontains=term) | Q(plot__in=prefetch))
        return queryset

