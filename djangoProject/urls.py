from django.contrib import admin
from django.http import JsonResponse
from django.urls import path, include
from rest_framework import routers
from rest_framework.authtoken.views import obtain_auth_token

from api.api_views.agricultural_year_view import AgriculturalYearSearchByNameViewSet, AgriculturalYearsViewSet
from api.api_views.farm_view import FarmSearchByNameViewSet, FarmsViewSet
from api.api_views.recommendation_view import GenerateRecommendationListApiView
import rest_framework
from api.views import PlotsViewSet, GridsViewSet, SoilSamplesViewSet, \
    RecommendationsViewSet, ChemicalLabReportSerializerViewSet, PhysicalLabReportSerializerViewSet, \
    BiologicalLabReportSerializerViewSet, Farm_AgriculturalYears_ListApiView, AgriculturalYears_Plot_ListApiView, \
    RegisterViewSet

router = routers.DefaultRouter()
router.register('api/search-farm-by-name', FarmSearchByNameViewSet, basename='Buscar propriedade pelo nome')
router.register('api/farm', FarmsViewSet, basename='Propriedade')
router.register('api/agricultural-year', AgriculturalYearsViewSet, basename='Ano agrícola')
router.register('api/plot', PlotsViewSet, basename='Talhão')
router.register('api/grid', GridsViewSet, basename='Grid')
router.register('api/sample', SoilSamplesViewSet, basename='Amostra de Solo')
router.register('api/recommendation', RecommendationsViewSet, basename='Recomendação')
router.register('api/chemical-lab-report', ChemicalLabReportSerializerViewSet, basename='Análise clínica Qímica')
router.register('api/physical-lab-report', PhysicalLabReportSerializerViewSet, basename='Análise clínica Física')
router.register('api/biological-lab-report', BiologicalLabReportSerializerViewSet, basename='Análise clínica Biológica')

# PARA AS .as_view()
# {'get': 'METHOD NAME'}
# {'post': 'METHOD NAME'}
# {'delete': 'METHOD NAME'}
# {'put': 'METHOD NAME'}

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', obtain_auth_token, name='api_token_auth'),
    path('register/', RegisterViewSet.as_view({'post': 'create'})),
    path('', include(router.urls)),
    # path('api/search-farm-by-name', FarmSearchByNameViewSet.as_view()),
    # path('api/search-farm-by-name/', FarmSearchByNameViewSet.as_view()),
    path('api/search-agricultural-year-by-name', AgriculturalYearSearchByNameViewSet.as_view()),
    path('api/agricultural-year/<int:pk>/farm/', Farm_AgriculturalYears_ListApiView.as_view()),
    path('api/plot/<int:pk>/agricultural-year/', AgriculturalYears_Plot_ListApiView.as_view()),
    path('api/recommendation/grid/<int:pk>/', GenerateRecommendationListApiView.as_view())
]
