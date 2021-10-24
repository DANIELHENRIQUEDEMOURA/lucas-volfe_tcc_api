MANAGEMENT_SYSTEM = (
    ('conventional', 'Convencional'),
    ('no-till', 'Plantio direto'),
    ('irrigated rice', 'Arroz irrigado'),
)

AREA_CONDITION = (
        ('in_all_cases', 'Em todos os casos'),
        ('system_implementation', 'Implantação do sistema'),
        ('Consolidated_system_no_restriction', 'Consolidado sem restrições'),
        ('Consolidated_system_with_restriction', 'Consolidado com restrições'),
        ('Sowing_in_dry_soil', 'Semeadura em solo seco'),
        ('Pre_germinated_or_seedling_transplant', 'Pré-germinado ou transplante de muda'),
    )

SOIL_SAMPLING = (
    ('0_10', '0_10'),
    ('0_20', '0_20'),
    ('10_20', '10_20'),
)

REFERENCE_PH = (
    ('6', 6),
    ('5,5', 5.5),
)

CULTURE_TO_BE_IMPLEMENTED = (
    ('corn', 'Milho'),
    ('soy', 'Soja')
)

PREDECESSOR_CULTURE = (
    ('grass', 'Gramínea'),
    ('legume', 'Leguminosa')
)

FIRST_OR_SECOND_PLANTING = (
    (1, 'Primeiro'),
    (2, 'Segundo')
)

PLANTING_TYPE = (
    ('harvest', 'Safra'),
    ('off-season', 'Safrinha')
)
