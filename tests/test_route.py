"""Tests unitaires pour la gestion des routes."""
from __future__ import annotations

from simulateur_trafic.models.route import Route
from simulateur_trafic.models.vehicule import Vehicule


def test_ajout_vehicule_unique(route_simple: Route, vehicule_exemple: Vehicule) -> None:
    """Une route ne doit contenir qu'une seule instance du meme vehicule."""

    route_simple.ajouter_vehicule(vehicule_exemple)
    route_simple.ajouter_vehicule(vehicule_exemple)
    assert len(route_simple.vehicules) == 1


def test_mise_a_jour_avance_vehicule(route_simple: Route, vehicule_exemple: Vehicule) -> None:
    """La mise a jour doit avancer les vehicules et signaler les reroutages."""

    route_simple.ajouter_vehicule(vehicule_exemple)
    vehicule_exemple.position = 990.0
    reroutages = route_simple.mettre_a_jour_vehicules(delta_t=2.0)
    assert vehicule_exemple.position == route_simple.longueur
    assert reroutages and reroutages[0][0] is vehicule_exemple
    assert reroutages[0][1] == 10.0
