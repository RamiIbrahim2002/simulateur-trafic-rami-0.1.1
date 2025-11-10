"""Tests unitaires cibles pour le comportement des vehicules."""
from __future__ import annotations

from simulateur_trafic.models.route import Route
from simulateur_trafic.models.vehicule import Vehicule


def test_vehicule_avance_modifie_position(route_simple: Route, vehicule_exemple: Vehicule) -> None:
    """L'appel a avancer doit deplacer le vehicule en fonction du temps et de la vitesse."""

    vehicule_exemple.avancer(5.0)
    assert vehicule_exemple.position == 50.0


def test_vehicule_ne_depasse_pas_route(route_simple: Route, vehicule_exemple: Vehicule) -> None:
    """Le vehicule doit etre bloque a la longueur maximale de sa route."""

    vehicule_exemple.position = 990.0
    surplus = vehicule_exemple.avancer(2.0)
    assert vehicule_exemple.position == route_simple.longueur
    assert surplus == 10.0


def test_changement_route_reinitialise_position(route_alternative: Route, vehicule_exemple: Vehicule) -> None:
    """Le changement de route doit reinitialiser la position du vehicule."""

    vehicule_exemple.position = 200.0
    vehicule_exemple.changer_de_route(route_alternative)
    assert vehicule_exemple.route is route_alternative
    assert vehicule_exemple.position == 0.0
