from rest_framework import viewsets, generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.http import JsonResponse
from api.models import Recommendation, ChemicalAnalysis, Farm, Grid
from api.models_choices import CULTURE_TO_BE_IMPLEMENTED, MANAGEMENT_SYSTEM
from api.serializer import RecommendationSerializer, ChemicalAnalysisSerializer, FarmSerializer, GridSerializer
from api.tables.cultures.nitrogen_6_1_14 import NITROGEN_6_1_14
from api.tables.cultures.phosphor_6_1_14 import PHOSPHOR_6_1_14
from api.tables.cultures.potassium_6_1_14 import POTASSIUM_6_1_14
from api.tables.npk_formulas import NPK_FORMULAS
from api.tables.table_5_2 import TABLE_5_2
from api.tables.table_5_3 import TABLE_5_3
from api.tables.table_6_1 import TABLE_6_1
from api.tables.table_6_4 import TABLE_6_4
from api.tables.table_6_9 import TABLE_6_9
from api.tables.table_8_4 import TABLE_8_4


class RecommendationsViewSet(viewsets.ModelViewSet):
    """Exibindo propriedades"""
    queryset = Recommendation.objects.all()
    serializer_class = RecommendationSerializer
    # Autenticação
    # authentication_classes = [BasicAuthentication]
    # permission_classes = [IsAuthenticated]


class GenerateRecommendationListApiView(generics.ListAPIView):
    serializer_class = RecommendationSerializer

    def get_queryset(self):
        analysis = ChemicalAnalysisSerializer(ChemicalAnalysis.objects.get(grid=self.kwargs['pk'])).data
        grid = GridSerializer(Grid.objects.get(pk=analysis['grid'])).data

        # Implementar metodo
        npk(grid, analysis)

        ret = {
            # "limestone_type": limestone_type,
            # "total_base": total_base,
            # "qty_P2_O5_ha": qty_P2_O5_ha,
            # "qty_K2_O_ha": qty_K2_O_ha,
            # "total_to_apply": total_to_apply,
            # "total_coverage": total_coverage,
            # "total_nitrogen": total_base + total_coverage,
        }
        return JsonResponse(ret)


def liming(grid, analysis):
    # Sistema de manejo?
    # Existe a possibilidade de alterações de valores
    # Disponibiliza o pH necessário para tomada de decisão 6 ou 5,5
    ph_reference = TABLE_5_3[grid['area_condition']]['ph_reference']
    decision_making_ph = TABLE_5_3[grid['area_condition']]['decision_making']['ph']
    decision_making_al = TABLE_5_3[grid['area_condition']]['decision_making']['al']

    if analysis['ph_water'] > decision_making_ph:
        return

    if analysis['ph_water'] > decision_making_ph and \
            analysis['al_mg_l'] >= decision_making_al:
        return

    # Quantidade de calcario (PRNT 100%)
    # pH desejado?
    qty_liming_prnt_100 = TABLE_5_2[analysis['smp']][ph_reference]

    total_to_apply = (qty_liming_prnt_100 * 100) / grid['prnt_applied']

    limestone_type = 'calcítico' if analysis['relation_ca_mg'] < 3 else 'dolomítico'

    return limestone_type, total_to_apply


def nitrogen(grid, analysis):

    # Somente em milho
    if grid['culture_to_be_implemented'] != 'corn':
        return

    organic_matter = analysis['organic_matter']
    yield_expectation_kg = grid['yield_expectation_kg']
    plant_density_hectare = grid['plant_density_hectare']

    qty_kg_N_ha = NITROGEN_6_1_14[grid['predecessor_culture']] \
        (organic_matter, yield_expectation_kg, plant_density_hectare)

    total_base = 0
    total_coverage = 0

    if grid['management_system'] == 'conventional':
        # Sugere-se aplica entre 10 e 30 kg de N/ha
        total_base = 30
        total_coverage = qty_kg_N_ha - total_base

    elif grid['management_system'] == 'no-till':
        # Sugere-se aplica entre 20 a 40 kg de N/ha
        total_base = 40
        total_coverage = qty_kg_N_ha - total_base

    return total_base, total_coverage


def phosphor(grid, analysis):
    clay_class = TABLE_6_1['clay'](analysis['clay'])
    phosphor_class = TABLE_6_4[clay_class](analysis['p_mg_l'])
    yield_expectation_kg = grid['yield_expectation_kg']
    qty_P2_O5_ha = PHOSPHOR_6_1_14[grid['first_or_second_planting']](phosphor_class, yield_expectation_kg)
    return qty_P2_O5_ha


def potassium(grid, analysis):
    potassium_class = TABLE_6_9(analysis['ctc_dm_3'], analysis['k_mg_l'])
    yield_expectation_kg = grid['yield_expectation_kg']
    qty_K2_O_ha = POTASSIUM_6_1_14[grid['first_or_second_planting']](potassium_class, yield_expectation_kg)
    return qty_K2_O_ha


def npk(grid, analysis):

    limestone_type, total_to_apply = liming(grid, analysis)
    total_base, total_coverage = nitrogen(grid, analysis)
    qty_P2_O5_ha = phosphor(grid, analysis)
    qty_K2_O_ha = potassium(grid, analysis)

    # Dividir por um número que proporcione uma relação (total_base)
    # Calcular relação entre nutrientes
    n = total_base / total_base
    p = qty_P2_O5_ha / total_base
    k = qty_K2_O_ha / total_base

    # Multiplicar a relação por um número inteiro
    # N fórmular prontas, ver fórmulas prontas na internet
    # Fórmula utilizada no exemplo: 9-33-12
    n_relation = n * 9
    p_relation = p * 9
    k_relation = k * 9

    # Calcular a quantidade que deve ser aplicada
    # Sempre começar pelo Potássio?
    # 100 da fórmula

    n_to_apply = total_base * 100 / n_relation
    p_to_apply = qty_P2_O5_ha * 100 / p_relation
    k_to_apply = qty_K2_O_ha * 100 / k_relation

    if total_coverage > 100:
        'Divide em 2 aplicações, nesse caso, preciso mecher em alguma formula anterior?'
        'Preciso gerar outra formula para aplicar em cobertura?'


    'https://drive.google.com/drive/u/0/folders/1fICMBOsv3dj-4xiSSxd9lTd4dkCiiE2O - 2021-6-14 50min'
    NPK_FORMULAS
    'ou'
    'Utilizar fertilizantes matérias primas, T. 8.4 pg 304'

    TABLE_8_4


    print('success')
