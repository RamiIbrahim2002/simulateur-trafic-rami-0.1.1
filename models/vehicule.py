"""Definition de la classe Vehicule utilisee dans la simulation."""
from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # Evite les import circulaires au moment de l'execution.
    from .route import Route


@dataclass
class Vehicule:
    """Represente un vehicule evoluant sur une route du reseau."""

    identifiant: str
    route: "Route"
    position: float
    vitesse: float

    def avancer(self, delta_t: float) -> float:
        """Deplace le vehicule sur sa route pendant delta_t secondes.

        Retourne la distance restante a parcourir si la route est terminee.
        """

        vitesse_limitee = min(self.vitesse, self.route.limite_vitesse)
        distance = vitesse_limitee * delta_t
        return self.consommer_distance(distance)

    def consommer_distance(self, distance: float) -> float:
        """Consomme une distance donnee et retourne le surplus eventuel."""

        self.position += distance
        if self.position > self.route.longueur:
            surplus = self.position - self.route.longueur
            self.position = self.route.longueur
            return surplus
        return 0.0

    def changer_de_route(self, nouvelle_route: "Route") -> None:
        """Affecte une nouvelle route et reinitialise la position."""

        self.route = nouvelle_route
        self.position = 0.0

    def etat(self) -> dict[str, float | str]:
        """Expose un etat simplifie exploite par les composants d'analyse."""

        return {
            "id": self.identifiant,
            "route": self.route.nom,
            "position": self.position,
            "vitesse": min(self.vitesse, self.route.limite_vitesse),
        }
