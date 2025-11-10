"""Definition des entites Route et Intersection."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Tuple


@dataclass
class Intersection:
    """Represente un noeud du reseau routier."""

    nom: str
    routes_sortantes: List[str]
    routes_entrantes: List[str]

    def destinations_possibles(self) -> List[str]:
        """Retourne la liste des routes disponibles pour quitter ce noeud."""

        return list(self.routes_sortantes)


@dataclass
class Route:
    """Represente une voie de circulation reliant deux intersections."""

    nom: str
    longueur: float
    limite_vitesse: float
    depart: str
    arrivee: str
    vehicules: List["Vehicule"] = field(default_factory=list)

    def ajouter_vehicule(self, vehicule: "Vehicule") -> None:
        """Place un vehicule sur la route si ce n'est pas deja fait."""

        if vehicule not in self.vehicules:
            self.vehicules.append(vehicule)

    def retirer_vehicule(self, vehicule: "Vehicule") -> None:
        """Retire proprement un vehicule de la route."""

        if vehicule in self.vehicules:
            self.vehicules.remove(vehicule)

    def mettre_a_jour_vehicules(self, delta_t: float) -> List[Tuple["Vehicule", float]]:
        """Fait avancer les vehicules et signale ceux qui atteignent la fin."""

        reroutages: List[Tuple["Vehicule", float]] = []
        for vehicule in list(self.vehicules):
            surplus = vehicule.avancer(delta_t)
            if vehicule.position >= self.longueur:
                reroutages.append((vehicule, surplus))
        return reroutages

    def densite(self) -> float:
        """Retourne le ratio vehicules / longueur pour les analyses."""

        if self.longueur == 0:
            return 0.0
        return len(self.vehicules) / self.longueur

    def etat(self) -> dict[str, float | str]:
        """Expose des donnees agregees pour les rapports."""

        return {
            "nom": self.nom,
            "vehicules": len(self.vehicules),
            "densite": self.densite(),
        }


from .vehicule import Vehicule  # Import tardif pour eviter les references circulaires
