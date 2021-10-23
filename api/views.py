from rest_framework import viewsets, generics
from api.models import Farm, AgriculturalYear, Plot, Grid, SoilSample, \
    Recommendation, ChemicalLabReport, PhysicalLabReport, BiologicalLabReport
from api.serializer import PlotSerializer, GridSerializer, \
    SoilSampleSerializer, RecommendationSerializer, ChemicalLabReportSerializer, PhysicalLabReportSerializer, BiologicalLabReportSerializer, \
    Farm_AgriculturalYears_Serializer, AgriculturalYears_Plot_Serializer


class PlotsViewSet(viewsets.ModelViewSet):
    queryset = Plot.objects.all()
    serializer_class = PlotSerializer


class GridsViewSet(viewsets.ModelViewSet):
    queryset = Grid.objects.all()
    serializer_class = GridSerializer


class SoilSamplesViewSet(viewsets.ModelViewSet):
    queryset = SoilSample.objects.all()
    serializer_class = SoilSampleSerializer


class RecommendationsViewSet(viewsets.ModelViewSet):
    queryset = Recommendation.objects.all()
    serializer_class = RecommendationSerializer


class ChemicalLabReportSerializerViewSet(viewsets.ModelViewSet):
    queryset = ChemicalLabReport.objects.all()
    serializer_class = ChemicalLabReportSerializer

class PhysicalLabReportSerializerViewSet(viewsets.ModelViewSet):
    queryset = PhysicalLabReport.objects.all()
    serializer_class = PhysicalLabReportSerializer

class BiologicalLabReportSerializerViewSet(viewsets.ModelViewSet):
    queryset = BiologicalLabReport.objects.all()
    serializer_class = BiologicalLabReportSerializer




class Farm_AgriculturalYears_ListApiView(generics.ListAPIView):
    serializer_class = Farm_AgriculturalYears_Serializer

    def get_queryset(self):
        return AgriculturalYear.objects.filter(farm_id=self.kwargs['pk'])


class AgriculturalYears_Plot_ListApiView(generics.ListAPIView):
    serializer_class = AgriculturalYears_Plot_Serializer

    def get_queryset(self):
        return Plot.objects.filter(culture_to_be_implemented=11,  agricultural_year=self.kwargs['pk'])
