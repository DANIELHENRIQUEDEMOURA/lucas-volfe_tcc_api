from rest_framework import viewsets, status
from rest_framework.authentication import TokenAuthentication
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q

from api.models import AgriculturalYear, Farm, Grid, Plot, SoilAnalysis, SoilSample
from api.serializer import SoilSampleSerializer


class SoilSamplesViewSet(viewsets.ModelViewSet):
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated,)
    serializer_class = SoilSampleSerializer 

    def get_queryset(self):
        filter_user = get_user_filter_soil_sample(self.request.user)
        return SoilSample.objects.filter(filter_user)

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
        instance.soil_analysis=SoilAnalysis.objects.get(pk=request.data['soil_analysis']['id'])
        serializer = SoilSampleSerializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        serializer.update(instance, serializer.validated_data)
        return Response(serializer.data, status=status.HTTP_200_OK)


def get_user_filter_soil_sample(user_auth):
    prefetch_f = Farm.objects.filter(user=user_auth)
    prefetch_p = Plot.objects.filter(farm__in=prefetch_f)
    prefetch_g = Grid.objects.filter(plot__in=prefetch_p)
    prefetch_ay = AgriculturalYear.objects.filter(plot__in=prefetch_p)
    prefetch_sa = SoilAnalysis.objects.filter(Q(grid__in=prefetch_g) & Q(agricultural_year__in=prefetch_ay))
    return Q(soil_analysis__in=prefetch_sa)

