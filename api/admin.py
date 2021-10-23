from django.contrib import admin
from api.models import Farm, AgriculturalYear, Plot, Grid, SoilSample, Recommendation, ChemicalLabReport, BiologicalLabReport, PhysicalLabReport


class Farms(admin.ModelAdmin):
    # list_display = ('id', 'name')
    # list_display_links = ('id', 'name')
    # search_fields = ('id', 'name')
    list_per_page = 20


class AgriculturalYears(admin.ModelAdmin):
    # list_display = ('id', 'farm', 'period')
    # list_display_links = list_display
    # search_fields = list_display
    list_per_page = 20


class Plots(admin.ModelAdmin):
    # list_display = ('id', 'agricultural_year', 'culture_to_be_implemented', 'management_system', 'agricultural_year_type',
    #                 'yield_expectation_kg', 'predecessor_culture', 'plant_density_hectare', 'first_or_second_planting')
    # list_display_links = list_display
    # search_fields = list_display
    list_per_page = 20


class Grids(admin.ModelAdmin):
    # list_display = ('id', 'plot', 'name', 'lat', 'lng')
    # , 'seed',
    # 'area_m2', 'harvested_bags', 'planting_date', 'harvest_date',
    # list_display_links = list_display
    # search_fields = list_display
    list_per_page = 20


class SoilSamples(admin.ModelAdmin):
    # list_display = ('id', 'grid', 'lat', 'lng', 'accuracy', 'collect_date', 'weight_g')
    # list_display_links = list_display
    # search_fields = list_display
    list_per_page = 20


class Recommendations(admin.ModelAdmin):
    # list_display = ('id', 'grid', 'npk')
    # list_display_links = list_display
    # search_fields = list_display
    list_per_page = 20


class ChemicalLabReports(admin.ModelAdmin):
    # list_display = ('id', 'grid', 'analysis_date', 'number_lab', 'reference', 'ph_water', 'smp', 'ca_mg_l', 'clay',
    #                 'organic_matter', 'p_mg_l', 'k_mg_l', 'k_cmol_l', 'k_ctc_percent')
    # list_display_links = list_display
    # search_fields = list_display
    list_per_page = 20

    
class PhysicalLabReports(admin.ModelAdmin):
    # list_display = ('id', 'grid', 'analysis_date', 'number_lab', 'reference', 'ph_water', 'smp', 'ca_mg_l', 'clay',
    #                 'organic_matter', 'p_mg_l', 'k_mg_l', 'k_cmol_l', 'k_ctc_percent')
    # list_display_links = list_display
    # search_fields = list_display
    list_per_page = 20


class BiologicalLabReports(admin.ModelAdmin):
    # list_display = ('id', 'grid', 'analysis_date', 'number_lab', 'reference', 'ph_water', 'smp', 'ca_mg_l', 'clay',
    #                 'organic_matter', 'p_mg_l', 'k_mg_l', 'k_cmol_l', 'k_ctc_percent')
    # list_display_links = list_display
    # search_fields = list_display
    list_per_page = 20


admin.site.register(Farm, Farms)
admin.site.register(Plot, Plots)
admin.site.register(AgriculturalYear, AgriculturalYears)
admin.site.register(Grid, Grids)
admin.site.register(SoilSample, SoilSamples)
admin.site.register(Recommendation, Recommendations)
admin.site.register(ChemicalLabReport, ChemicalLabReports)
admin.site.register(PhysicalLabReport, PhysicalLabReports)
admin.site.register(BiologicalLabReport, BiologicalLabReports)




