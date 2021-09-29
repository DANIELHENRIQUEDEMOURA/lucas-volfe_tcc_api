from rest_framework import viewsets, generics
from rest_framework.response import Response

from api.models import AgriculturalYear
from api.serializer import AgriculturalYearSerializer


class AgriculturalYearsViewSet(viewsets.ModelViewSet):
    queryset = AgriculturalYear.objects.all()
    serializer_class = AgriculturalYearSerializer

    def create(self, request, *args, **kwargs):
        serializer = AgriculturalYearSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def update(self, request, *args, **kwargs):
        serializer = AgriculturalYearSerializer(instance=self.get_object(), data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)


class AgriculturalYearSearchByNameViewSet(generics.ListAPIView):
    queryset = AgriculturalYear.objects.all()
    serializer_class = AgriculturalYearSerializer
    # permission_classes = [IsAdminUser]

    def get_queryset(self):
        queryset = AgriculturalYear.objects.filter(name__icontains=self.request.GET.get('searchTerm', '')[:-1])
        return queryset

    def list(self):
        queryset = AgriculturalYear.objects.filter(name__icontains=self.request.GET.get('searchTerm', '')[:-1])
        return queryset

