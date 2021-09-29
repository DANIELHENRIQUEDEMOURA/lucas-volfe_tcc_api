from django.contrib import admin
from django.http import JsonResponse
from django.urls import path, include
from rest_framework import routers

from api.api_views.agricultural_year_view import AgriculturalYearSearchByNameViewSet, AgriculturalYearsViewSet
from api.api_views.farm_view import FarmSearchByNameViewSet, FarmsViewSet
from api.api_views.recommendation_view import GenerateRecommendationListApiView
from api.views import PlotsViewSet, GridsViewSet, SamplesViewSet, \
    RecommendationsViewSet, ChemicalAnalysissViewSet, IqsReportsViewSet, Farm_AgriculturalYears_ListApiView, \
    AgriculturalYears_Plot_ListApiView

router = routers.DefaultRouter()
router.register('api/search-farm-by-name', FarmSearchByNameViewSet, basename='Buscar propriedade pelo nome')
router.register('api/farm', FarmsViewSet, basename='Propriedade')
router.register('api/agricultural-year', AgriculturalYearsViewSet, basename='Ano agrícola')
router.register('api/plot', PlotsViewSet, basename='Talhão')
router.register('api/grid', GridsViewSet, basename='Grid')
router.register('api/sample', SamplesViewSet, basename='Amostra')
router.register('api/recommendation', RecommendationsViewSet, basename='Recomendação')
router.register('api/chemical-analysis', ChemicalAnalysissViewSet, basename='Análise clínica')
router.register('api/iqs-report', IqsReportsViewSet, basename='Indices IQS')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(router.urls)),
    # path('api/search-farm-by-name', FarmSearchByNameViewSet.as_view()),
    # path('api/search-farm-by-name/', FarmSearchByNameViewSet.as_view()),
    # path('api/search-agricultural-year-by-name', AgriculturalYearSearchByNameViewSet.as_view()),
    path('api/agricultural-year/<int:pk>/farm/', Farm_AgriculturalYears_ListApiView.as_view()),
    path('api/plot/<int:pk>/agricultural-year/', AgriculturalYears_Plot_ListApiView.as_view()),
    path('api/recommendation/grid/<int:pk>/', GenerateRecommendationListApiView.as_view())
]
