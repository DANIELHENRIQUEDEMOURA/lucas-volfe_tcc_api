from django.db import models
from django.contrib.auth.models import User

from api.models_choices import CULTURE_TO_BE_IMPLEMENTED, MANAGEMENT_SYSTEM, PREDECESSOR_CULTURE, AREA_CONDITION


class Farm(models.Model):
    name = models.CharField(max_length=100)
    city = models.CharField(max_length=100, null=True, default=None, blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)


class AgriculturalYear(models.Model):
    farm = models.ForeignKey(Farm, on_delete=models.CASCADE, null=True)
    period = models.CharField(max_length=100, default=None, blank=True, null=True)


class Plot(models.Model):
    agricultural_year = models.ForeignKey(AgriculturalYear, on_delete=models.CASCADE, null=True)


class Grid(models.Model):

    culture_to_be_implemented = models.CharField(max_length=60, choices=CULTURE_TO_BE_IMPLEMENTED, blank=False,
                                                 null=False)

    area_condition = models.CharField(max_length=60, choices=AREA_CONDITION, blank=False, null=False)
    management_system = models.CharField(max_length=30, choices=MANAGEMENT_SYSTEM, blank=False, null=False)
    yield_expectation_kg = models.IntegerField()
    predecessor_culture = models.CharField(max_length=20, choices=PREDECESSOR_CULTURE, blank=False, null=False)
    plant_density_hectare = models.IntegerField()
    first_or_second_planting = models.IntegerField()
    plot = models.ForeignKey(Plot, on_delete=models.CASCADE, null=True)
    name = models.CharField(max_length=100, default=None, blank=True)
    lat = models.CharField(max_length=20, default=None, blank=True)
    lng = models.CharField(max_length=20, default=None, blank=True)
    seed = models.CharField(max_length=100, default=None, blank=True, null=True)
    area_m2 = models.FloatField(null=True, default=0, blank=True)
    harvested_bags = models.IntegerField(null=True, default=0, blank=True)
    planting_date = models.DateTimeField(null=True, default=None, blank=True)
    harvest_date = models.DateTimeField(null=True, default=None, blank=True)
    prnt_applied = models.FloatField(null=True, default=75, blank=True)


class Sample(models.Model):
    grid = models.ForeignKey(Grid, on_delete=models.CASCADE, null=True)
    lat = models.CharField(max_length=20, default=None, blank=True)
    lng = models.CharField(max_length=20, default=None, blank=True)
    accuracy = models.CharField(max_length=20, default=None, blank=True)
    collect_date = models.DateTimeField(null=True, default=None, blank=True)
    weight_g = models.FloatField(default=None, blank=True)


class Recommendation(models.Model):
    grid = models.ForeignKey(Grid, on_delete=models.CASCADE, null=True)
    npk = models.CharField(max_length=20, default=None, blank=True)


class ChemicalAnalysis(models.Model):
    grid = models.ForeignKey(Grid, on_delete=models.CASCADE, null=True)
    analysis_date = models.DateTimeField(null=True, default=None, blank=True)
    number_lab = models.CharField(max_length=100, default=None)
    reference = models.CharField(max_length=100, default=None)

    # LIMING -calagem
    ph_water = models.FloatField()
    smp = models.FloatField()
    relation_ca_mg = models.FloatField()

    # NITROGEN
    clay = models.FloatField()
    organic_matter = models.FloatField()

    # PHOSPHOR
    p_mg_l = models.FloatField()

    # POTASSIUM
    k_mg_l = models.FloatField()
    ctc_dm_3 = models.FloatField()


class IqsReport(models.Model):
    grid = models.ForeignKey(Grid, on_delete=models.CASCADE, null=True)
    analysis_date = models.DateTimeField(null=True, default=None, blank=True)
