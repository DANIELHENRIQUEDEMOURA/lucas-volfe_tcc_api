import math, json

from django.http import JsonResponse


class SoilQualityService():
    def generate_iqs(self, analysis):
        ret = {
            'iqs': {
                'formule': (0, 0, 0),
                'total_tn_hac': 1
            }
        }
        return ret

    def classify_soil(self, analysis):
        ret = {
            'class': {
                'formule': (0, 0, 0),
                'total_tn_hac': 1
            }
        }
        return ret

# REFERENCIA PARA O FUTURO
class Iqs:
    def toJSON(self):
        return json.dumps(self, default=lambda o: o.__dict__, 
            sort_keys=True, indent=4)

# REFERENCIA PARA O FUTURO
class SoilClass:
    def toJSON(self):
        return json.dumps(self, default=lambda o: o.__dict__, 
            sort_keys=True, indent=4)

