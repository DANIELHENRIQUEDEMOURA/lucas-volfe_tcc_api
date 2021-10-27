from rest_framework import viewsets, generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from api.models import Grid, Plot
from api.serializer import GridSerializer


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


class GridSearchByNameViewSet(generics.ListAPIView):
    permission_classes = (IsAuthenticated,)
    queryset = Grid.objects.all()
    serializer_class = GridSerializer

    def get_queryset(self):
        queryset = Grid.objects.filter(name__icontains=self.request.GET.get('searchTerm', '')[:-1])
        return queryset

    def list(self):
        queryset = Grid.objects.filter(name__icontains=self.request.GET.get('searchTerm', '')[:-1])
        return queryset

