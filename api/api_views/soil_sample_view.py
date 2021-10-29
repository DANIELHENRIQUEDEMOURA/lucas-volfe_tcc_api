from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q

from api.models import SoilAnalysis
from api.serializer import SoilSampleSerializer


class SoilSamplesViewSet(viewsets.ModelViewSet):
    permission_classes = (IsAuthenticated,)
    serializer_class = SoilSampleSerializer

    def create(self, request, *args, **kwargs):
        serializer = SoilSampleSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(
            soil_analysis=SoilAnalysis.objects.get(pk=request.data['soil_analysis']['id'])
        )
        return Response(serializer.data)

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        instance.soil_analysis = SoilAnalysis.objects.get(pk=request.data['soil_analysis']['id'])
        serializer = SoilSampleSerializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        serializer.update(instance, serializer.validated_data)
        return Response(serializer.data, status=status.HTTP_200_OK)

