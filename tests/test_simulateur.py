"""Tests d'integration pour le simulateur complet."""
from __future__ import annotations

from simulateur_trafic.core.simulateur import Simulateur


def test_simulateur_initialisation(simulateur_instance: Simulateur) -> None:
    """Le simulateur doit charger correctement le reseau a partir du fichier."""

    assert simulateur_instance.reseau.routes
    assert simulateur_instance.reseau.vehicules


def test_simulation_minimale(simulateur_instance: Simulateur, tmp_path) -> None:
    """Une simulation de quelques tours doit produire historique et statistiques."""

    simulateur_instance.lancer_simulation(
        n_tours=5,
        delta_t=30,
        afficher_console=False,
        tracer_graphiques=False,
        exporter_resultats=False,
        dossier_export=tmp_path,
    )
    assert len(simulateur_instance.historique) == 5
    assert len(simulateur_instance.analyseur.historique_vitesses) == 5
    stats = simulateur_instance.analyseur.resultats_globaux()
    assert "vitesse_moyenne" in stats
    assert "temps_parcours_moyen" in stats
