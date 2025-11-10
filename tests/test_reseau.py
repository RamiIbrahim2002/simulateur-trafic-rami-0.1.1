"""Tests verifies pour la cohesion globale du reseau routier."""
from __future__ import annotations

from simulateur_trafic.models.reseau import ReseauRoutier
from simulateur_trafic.models.route import Intersection, Route


def test_ajout_entites_reseau(reseau_simple: ReseauRoutier, route_alternative: Route) -> None:
    """Le reseau doit permettre l'ajout de nouvelles routes et intersections."""

    nouvelle_intersection = Intersection(
        nom="I3",
        routes_sortantes=[],
        routes_entrantes=["A2"],
    )
    reseau_simple.ajouter_route(route_alternative)
    reseau_simple.ajouter_intersection(nouvelle_intersection)
    assert route_alternative.nom in reseau_simple.routes
    assert nouvelle_intersection.nom in reseau_simple.intersections


def test_mise_a_jour_globale(reseau_cycle: dict) -> None:
    """La mise a jour globale doit rerouter les vehicules arrivant en fin de parcours."""

    reseau: ReseauRoutier = reseau_cycle["reseau"]
    vehicule = reseau_cycle["vehicule"]
    rng = reseau_cycle["rng"]
    mouvements = reseau.mettre_a_jour(delta_t=4.0, rng=rng)
    assert vehicule.route.nom == "R2"
    assert vehicule.position == 30.0
    assert mouvements["mouvements"]
    assert mouvements["mouvements"][0]["route"] == "R2"
