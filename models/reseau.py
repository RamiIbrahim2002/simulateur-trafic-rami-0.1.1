"""Gestion du reseau routier et des interactions entre routes et vehicules."""
from __future__ import annotations

import json
from pathlib import Path
from random import Random
from typing import Dict, List, Tuple

from .route import Intersection, Route
from .vehicule import Vehicule


class ReseauRoutier:
    """Agrege routes, intersections et vehicules du simulateur."""

    def __init__(
        self,
        routes: Dict[str, Route],
        intersections: Dict[str, Intersection],
        vehicules: Dict[str, Vehicule],
    ) -> None:
        self.routes = routes
        self.intersections = intersections
        self.vehicules = vehicules

    @classmethod
    def depuis_fichier(cls, chemin: str | Path) -> "ReseauRoutier":
        """Construit un reseau a partir d'un fichier JSON de configuration."""

        data = json.loads(Path(chemin).read_text(encoding="utf-8"))
        routes = {
            route_data["nom"]: Route(
                nom=route_data["nom"],
                longueur=float(route_data["longueur"]),
                limite_vitesse=float(route_data["limite_vitesse"]),
                depart=route_data["depart"],
                arrivee=route_data["arrivee"],
            )
            for route_data in data["routes"]
        }
        intersections = {
            section["nom"]: Intersection(
                nom=section["nom"],
                routes_sortantes=list(section["routes_sortantes"]),
                routes_entrantes=list(section["routes_entrantes"]),
            )
            for section in data["intersections"]
        }
        vehicules: Dict[str, Vehicule] = {}
        for vehicule_data in data["vehicules"]:
            route = routes[vehicule_data["route"]]
            vehicule = Vehicule(
                identifiant=vehicule_data["id"],
                route=route,
                position=float(vehicule_data["position"]),
                vitesse=float(vehicule_data["vitesse"]),
            )
            route.ajouter_vehicule(vehicule)
            vehicules[vehicule.identifiant] = vehicule
        return cls(routes=routes, intersections=intersections, vehicules=vehicules)

    def ajouter_route(self, route: Route) -> None:
        """Insere ou remplace une route dans le reseau."""

        self.routes[route.nom] = route

    def ajouter_intersection(self, intersection: Intersection) -> None:
        """Insere ou remplace une intersection du reseau."""

        self.intersections[intersection.nom] = intersection

    def ajouter_vehicule(self, vehicule: Vehicule) -> None:
        """Reference un vehicule et s'assure qu'il est lie a sa route."""

        route = self.routes.get(vehicule.route.nom)
        if route is None:
            raise ValueError(f"Route inconnue pour le vehicule {vehicule.identifiant}")
        self.vehicules[vehicule.identifiant] = vehicule
        if vehicule not in route.vehicules:
            route.ajouter_vehicule(vehicule)

    def mettre_a_jour(self, delta_t: float, rng: Random) -> Dict[str, List[dict]]:
        """Fait evoluer toutes les routes et gere les changements d'itineraire."""

        mouvements: List[dict] = []
        reroutages: List[Tuple[Route, Vehicule, float]] = []
        for route in self.routes.values():
            for vehicule, surplus in route.mettre_a_jour_vehicules(delta_t):
                reroutages.append((route, vehicule, surplus))
        for route, vehicule, surplus in reroutages:
            route.retirer_vehicule(vehicule)
            courant = route
            restant = surplus
            while True:
                prochaine_route = self._choisir_route_suivante(courant, rng)
                if prochaine_route is None:
                    vehicule.route = courant
                    vehicule.position = courant.longueur
                    courant.ajouter_vehicule(vehicule)
                    mouvements.append(
                        {
                            "vehicule": vehicule.identifiant,
                            "route": courant.nom,
                            "terminaison": True,
                        }
                    )
                    break
                vehicule.changer_de_route(prochaine_route)
                prochaine_route.ajouter_vehicule(vehicule)
                mouvements.append(
                    {
                        "vehicule": vehicule.identifiant,
                        "route": prochaine_route.nom,
                        "terminaison": False,
                    }
                )
                if restant <= 0:
                    break
                restant = vehicule.consommer_distance(restant)
                if restant <= 0:
                    break
                prochaine_route.retirer_vehicule(vehicule)
                courant = prochaine_route
        return {"mouvements": mouvements}

    def _choisir_route_suivante(self, route_actuelle: Route, rng: Random) -> Route | None:
        """Choisit aleatoirement une route sortante depuis l'arrivee actuelle."""

        intersection = self.intersections.get(route_actuelle.arrivee)
        if not intersection:
            return None
        destinations = [self.routes[nom] for nom in intersection.destinations_possibles() if nom in self.routes]
        if not destinations:
            return None
        return rng.choice(destinations)

    def etat(self) -> dict:
        """Expose un etat complet du reseau pour les rapports et tests."""

        return {
            "routes": {nom: route.etat() for nom, route in self.routes.items()},
            "vehicules": {identifiant: vehicule.etat() for identifiant, vehicule in self.vehicules.items()},
        }
