from rest_framework import viewsets, generics
from api.models import Farm, AgriculturalYear, Plot, Grid, Sample, \
    Recommendation, ChemicalAnalysis, IqsReport
from api.serializer import PlotSerializer, GridSerializer, \
    SampleSerializer, RecommendationSerializer, ChemicalAnalysisSerializer, IqsReportSerializer, \
    Farm_AgriculturalYears_Serializer, AgriculturalYears_Plot_Serializer


class PlotsViewSet(viewsets.ModelViewSet):
    queryset = Plot.objects.all()
    serializer_class = PlotSerializer


class GridsViewSet(viewsets.ModelViewSet):
    queryset = Grid.objects.all()
    serializer_class = GridSerializer


class SamplesViewSet(viewsets.ModelViewSet):
    queryset = Sample.objects.all()
    serializer_class = SampleSerializer


class RecommendationsViewSet(viewsets.ModelViewSet):
    queryset = Recommendation.objects.all()
    serializer_class = RecommendationSerializer


class ChemicalAnalysissViewSet(viewsets.ModelViewSet):
    queryset = ChemicalAnalysis.objects.all()
    serializer_class = ChemicalAnalysisSerializer


class IqsReportsViewSet(viewsets.ModelViewSet):
    queryset = IqsReport.objects.all()
    serializer_class = IqsReportSerializer




class Farm_AgriculturalYears_ListApiView(generics.ListAPIView):
    serializer_class = Farm_AgriculturalYears_Serializer

    def get_queryset(self):
        return AgriculturalYear.objects.filter(farm_id=self.kwargs['pk'])


class AgriculturalYears_Plot_ListApiView(generics.ListAPIView):
    serializer_class = AgriculturalYears_Plot_Serializer

    def get_queryset(self):
        return Plot.objects.filter(culture_to_be_implemented=11,  agricultural_year=self.kwargs['pk'])
