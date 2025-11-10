"""Fixtures partagees pour les tests du simulateur de trafic."""
from __future__ import annotations

from random import Random
from typing import Dict

import pytest

from simulateur_trafic.core.simulateur import Simulateur
from simulateur_trafic.models.reseau import ReseauRoutier
from simulateur_trafic.models.route import Intersection, Route
from simulateur_trafic.models.vehicule import Vehicule


@pytest.fixture
def route_simple() -> Route:
    """Route de reference pour les tests unitaires simples."""

    return Route(nom="A1", longueur=1000.0, limite_vitesse=30.0, depart="I1", arrivee="I2")


@pytest.fixture
def route_alternative() -> Route:
    """Route secondaire reliant I2 a I3 pour tester les changements de trajectoire."""

    return Route(nom="A2", longueur=800.0, limite_vitesse=25.0, depart="I2", arrivee="I3")


@pytest.fixture
def intersection_i1() -> Intersection:
    """Intersection amont du reseau minimal."""

    return Intersection(nom="I1", routes_sortantes=["A1"], routes_entrantes=["A2"])


@pytest.fixture
def intersection_i2() -> Intersection:
    """Intersection aval du reseau minimal."""

    return Intersection(nom="I2", routes_sortantes=["A2"], routes_entrantes=["A1"])


@pytest.fixture
def vehicule_exemple(route_simple: Route) -> Vehicule:
    """Vehicule positionne a l'origine de la route_simple."""

    return Vehicule(identifiant="V1", route=route_simple, position=0.0, vitesse=10.0)


@pytest.fixture
def reseau_simple(
    route_simple: Route,
    intersection_i1: Intersection,
    intersection_i2: Intersection,
    vehicule_exemple: Vehicule,
) -> ReseauRoutier:
    """Reseau minimal compose d'une route et deux intersections."""

    reseau = ReseauRoutier(routes={}, intersections={}, vehicules={})
    reseau.ajouter_route(route_simple)
    reseau.ajouter_intersection(intersection_i1)
    reseau.ajouter_intersection(intersection_i2)
    reseau.ajouter_vehicule(vehicule_exemple)
    return reseau


@pytest.fixture
def reseau_cycle() -> Dict[str, object]:
    """Reseau circulaire pour tester la mise a jour et le reroutage."""

    route_aller = Route(nom="R1", longueur=120.0, limite_vitesse=15.0, depart="J1", arrivee="J2")
    route_retour = Route(nom="R2", longueur=150.0, limite_vitesse=15.0, depart="J2", arrivee="J1")
    intersection_j1 = Intersection(nom="J1", routes_sortantes=["R1"], routes_entrantes=["R2"])
    intersection_j2 = Intersection(nom="J2", routes_sortantes=["R2"], routes_entrantes=["R1"])
    reseau = ReseauRoutier(routes={}, intersections={}, vehicules={})
    reseau.ajouter_route(route_aller)
    reseau.ajouter_route(route_retour)
    reseau.ajouter_intersection(intersection_j1)
    reseau.ajouter_intersection(intersection_j2)
    vehicule = Vehicule(identifiant="VCYCLE", route=route_aller, position=90.0, vitesse=15.0)
    reseau.ajouter_vehicule(vehicule)
    return {"reseau": reseau, "vehicule": vehicule, "route_retour": route_retour, "rng": Random(0)}


@pytest.fixture
def simulateur_instance() -> Simulateur:
    """Instance de simulateur basee sur la configuration fournie."""

    return Simulateur(seed=1)
