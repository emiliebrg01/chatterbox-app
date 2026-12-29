"""Test de régression : le filigrane de Chatterbox doit pouvoir être créé.

Bug du 29/12/2026 : perth a besoin de pkg_resources, absent de setuptools
à partir de la version 82. perth cache l'erreur et met None à la place.
"""

import perth


def test_le_filigrane_peut_etre_cree():
    # Même appel que Chatterbox à la fin du chargement du modèle.
    filigrane = perth.PerthImplicitWatermarker()

    assert isinstance(filigrane, perth.WatermarkerBase)
