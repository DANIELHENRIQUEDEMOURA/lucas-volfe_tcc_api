from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q

from api.models import AgriculturalYear, BiologicalLabReport, ChemicalLabReport, Grid, PhysicalLabReport, SoilAnalysis
from api.serializer import SoilAnalysis_Grid_AgriculturalYear_Serializer, SoilAnalysisSerializer


class SoilAnalysesViewSet(viewsets.ModelViewSet):
    permission_classes = (IsAuthenticated,)
    queryset = SoilAnalysis.objects.all()
    serializer_class = SoilAnalysisSerializer 

    def create(self, request, *args, **kwargs):
        serializer = SoilAnalysisSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer = self.set_lab_reports(serializer, request.data)
        serializer.save(
            grid=Grid.objects.get(pk=request.data['grid']['id']),
            agricultural_year=AgriculturalYear.objects.get(pk=request.data['agricultural_year']['id'])
        )
        return Response(serializer.data)

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        instance = self.set_lab_reports(instance, request.data)
        instance.grid=Grid.objects.get(pk=request.data['grid']['id'])
        instance.agricultural_year=AgriculturalYear.objects.get(pk=request.data['agricultural_year']['id'])
        serializer = SoilAnalysisSerializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        serializer.update(instance, serializer.validated_data)
        return Response(serializer.data, status=status.HTTP_200_OK)


    def set_lab_reports(self, instance, request_data):
        if (isinstance(instance, SoilAnalysisSerializer)):
            instance.data = self.set_lab_reports_fields(instance.data, request_data)
        else:
            instance = self.set_lab_reports_fields(instance, request_data)

        return instance


    def set_lab_reports_fields(self, instance, request_data):
        if (request_data['physical_lab_report']):
            instance.physical_lab_report=PhysicalLabReport.objects.get(pk=request_data['physical_lab_report']['id'])
        if (request_data['biological_lab_report']):
            instance.biological_lab_report=BiologicalLabReport.objects.get(pk=request_data['biological_lab_report']['id'])
        if (request_data['chemical_lab_report']):
            instance.chemical_lab_report=ChemicalLabReport.objects.get(pk=request_data['chemical_lab_report']['id'])

        return instance


class SoilAnalysesSearchByNameViewSet(viewsets.ModelViewSet):
    permission_classes = (IsAuthenticated,)
    serializer_class = SoilAnalysis_Grid_AgriculturalYear_Serializer

    def get_queryset(self):
        term = self.request.GET.get('searchTerm', '')
        prefetch_grid = Grid.objects.filter(Q(identifier__icontains=term) | Q(area_hectare__icontains=term))
        prefetch_ay = AgriculturalYear.objects.filter(planting_date__icontains=term)
        queryset = SoilAnalysis.objects.filter(Q(grid__in=prefetch_grid) | Q(agricultural_year__in=prefetch_ay))
        return queryset

