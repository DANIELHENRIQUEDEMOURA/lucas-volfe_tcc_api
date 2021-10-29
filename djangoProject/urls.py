from django.contrib import admin
from django.http import JsonResponse
from django.urls import path, include
from rest_framework import routers
from rest_framework.authtoken.views import obtain_auth_token

from api.api_views.agricultural_year_view import AgriculturalYearSearchByNameViewSet, AgriculturalYearsViewSet
from api.api_views.farm_view import FarmSearchByNameViewSet, FarmsViewSet
from api.api_views.plot_view import PlotSearchByNameViewSet, PlotsViewSet
from api.api_views.grid_view import GridSearchByNameViewSet, GridsViewSet
from api.api_views.soil_sample_view import SoilSamplesViewSet
from api.api_views.soil_analysis_view import SoilAnalysesSearchByNameViewSet, SoilAnalysesViewSet
# from api.api_views.recommendation_view import GenerateRecommendationListApiView

from api.views import RecommendationsViewSet, \
    ChemicalLabReportSerializerViewSet, PhysicalLabReportSerializerViewSet, \
    BiologicalLabReportSerializerViewSet, RegisterViewSet

router = routers.DefaultRouter()
# SEARCHERS
router.register('api/farm/search-farm-by-name', FarmSearchByNameViewSet, basename='Buscar propriedade pelo nome')
router.register('api/plot/search-plot-by-name', PlotSearchByNameViewSet, basename='Buscar talhão pelo nome')
router.register('api/agricultural-year/search-agricultural-year-by-name', AgriculturalYearSearchByNameViewSet, basename='Buscar ano agrícola nome')
router.register('api/grid/search-grid-by-name', GridSearchByNameViewSet, basename='Buscar grid pelo nome')
router.register('api/soil-analysis/search-soil-analysis-by-name', SoilAnalysesSearchByNameViewSet, basename='Buscar análise do solo pelo nome')
# APIS
router.register('api/farm', FarmsViewSet, basename='Propriedade')
router.register('api/agricultural-year', AgriculturalYearsViewSet, basename='Ano agrícola')
router.register('api/plot', PlotsViewSet, basename='Talhão')
router.register('api/grid', GridsViewSet, basename='Grid')
router.register('api/chemical-lab-report', ChemicalLabReportSerializerViewSet, basename='Análise clínica Qímica')
router.register('api/physical-lab-report', PhysicalLabReportSerializerViewSet, basename='Análise clínica Física')
router.register('api/biological-lab-report', BiologicalLabReportSerializerViewSet, basename='Análise clínica Biológica')
router.register('api/soil-analysis', SoilAnalysesViewSet, basename='Amostra de Solo')
router.register('api/soil-sample', SoilSamplesViewSet, basename='Amostra de Solo')
# router.register('api/recommendation', RecommendationsViewSet, basename='Recomendação')

# PARA AS .as_view()
# {'get': 'METHOD NAME'}
# {'post': 'METHOD NAME'}
# {'delete': 'METHOD NAME'}
# {'put': 'METHOD NAME'}

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/login/', obtain_auth_token, name='api_token_auth'),
    path('api/register/', RegisterViewSet.as_view({'post': 'create'})),
    path('', include(router.urls))
]
