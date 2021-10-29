from django.contrib.auth.models import User
from rest_framework import viewsets, generics
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from api.models import AgriculturalYear, Plot, Grid, SoilSample, \
    Recommendation, ChemicalLabReport, PhysicalLabReport, BiologicalLabReport
from api.serializer import PlotSerializer, GridSerializer, \
    SoilSampleSerializer, RecommendationSerializer, ChemicalLabReportSerializer, PhysicalLabReportSerializer, \
    BiologicalLabReportSerializer, RegisterUserSerializer



class GridsViewSet(viewsets.ModelViewSet):
    permission_classes = (IsAuthenticated,)
    queryset = Grid.objects.all()
    serializer_class = GridSerializer


class SoilSamplesViewSet(viewsets.ModelViewSet):
    permission_classes = (IsAuthenticated,)
    queryset = SoilSample.objects.all()
    serializer_class = SoilSampleSerializer


class RecommendationsViewSet(viewsets.ModelViewSet):
    permission_classes = (IsAuthenticated,)
    queryset = Recommendation.objects.all()
    serializer_class = RecommendationSerializer


class ChemicalLabReportSerializerViewSet(viewsets.ModelViewSet):
    permission_classes = (IsAuthenticated,)
    queryset = ChemicalLabReport.objects.all()
    serializer_class = ChemicalLabReportSerializer


class PhysicalLabReportSerializerViewSet(viewsets.ModelViewSet):
    permission_classes = (IsAuthenticated,)
    queryset = PhysicalLabReport.objects.all()
    serializer_class = PhysicalLabReportSerializer


class BiologicalLabReportSerializerViewSet(viewsets.ModelViewSet):
    permission_classes = (IsAuthenticated,)
    queryset = BiologicalLabReport.objects.all()
    serializer_class = BiologicalLabReportSerializer


class RegisterViewSet(viewsets.GenericViewSet):
    permission_classes = (AllowAny,)

    def create(self, request):
        serializer = RegisterUserSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = User.objects.create(
            username=serializer.validated_data['username'],
            email=serializer.validated_data['email']
        )
        user.set_password(serializer.validated_data['password'])
        user.save()
        return Response({
            'user_id': user.pk,
            'email': user.email
        })
