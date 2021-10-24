"""É possível a criação de serializer somente para exibição de campos especificos, relacionando outros modelos"""
from django.contrib.auth.models import User
from rest_framework import serializers
from api.models import Farm, AgriculturalYear, Plot, Grid, SoilSample, Recommendation, \
    ChemicalLabReport, PhysicalLabReport, BiologicalLabReport
from api.validators import func_to_valid_serializer, validate_agricultural_year_period


class FarmSerializer(serializers.ModelSerializer):
    class Meta:
        model = Farm
        fields = '__all__'  # ['id', 'name']

    def validate(self, data):
        if not func_to_valid_serializer(data['name']):
            raise serializers.ValidationError({'key': 'Mensagem do erro'})
        return data


class AgriculturalYearSerializer(serializers.ModelSerializer):
    farm = serializers.PrimaryKeyRelatedField(many=False, read_only=True)

    class Meta:
        model = AgriculturalYear
        fields = '__all__'

    def validate(self, data):
        if not validate_agricultural_year_period(data['period']):
            raise serializers.ValidationError({'period': 'Formatação incorreta: XX/XX'})
        return data


class PlotSerializer(serializers.ModelSerializer):
    # farm_name = serializers.ReadOnlyField(source='farm.name')
    farm = FarmSerializer(many=False, read_only=True)

    class Meta:
        model = Plot
        fields = '__all__'


class GridSerializer(serializers.ModelSerializer):
    class Meta:
        model = Grid
        fields = '__all__'


class SoilSampleSerializer(serializers.ModelSerializer):
    class Meta:
        model = SoilSample
        fields = '__all__'


class RecommendationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Recommendation
        fields = '__all__'


class ChemicalLabReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChemicalLabReport
        fields = '__all__'


class PhysicalLabReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = PhysicalLabReport
        fields = '__all__'


class BiologicalLabReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = BiologicalLabReport
        fields = '__all__'


class Farm_AgriculturalYears_Serializer(serializers.ModelSerializer):
    # Para campos que possui choice como field:
    # serializers.SerializerMethodField()
    farm = serializers.ReadOnlyField(source='farm.name')

    class Meta:
        model = AgriculturalYear
        fields = '__all__'

    # def get_SerializerMethodField(self, obj):
    #     return obj.get_SerializerMethodField_display()


class AgriculturalYears_Plot_Serializer(serializers.ModelSerializer):
    culture_to_be_implemented = serializers.SerializerMethodField()

    class Meta:
        model = Plot
        fields = '__all__'

    def get_culture_to_be_implemented(self, obj):
        return obj.get_culture_to_be_implemented_display()


class RegisterUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('username', 'email', 'password')