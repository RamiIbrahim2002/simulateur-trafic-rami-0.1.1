"""Module responsable du calcul des statistiques de simulation."""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from typing import Dict, List

from ..models.reseau import ReseauRoutier


@dataclass
class Analyseur:
    """Agrege les donnees pour fournir indicateurs et rapports."""

    congestion_seuil: float = 0.002
    historique_vitesses: List[Dict[str, float]] = field(default_factory=list)
    historique_congestions: List[Dict[str, object]] = field(default_factory=list)
    historique_mouvements: List[Dict[str, object]] = field(default_factory=list)
    _temps_parcours: Dict[str, float] = field(default_factory=dict)

    def analyser(self, temps: float, reseau: ReseauRoutier, delta_t: float, mouvements: Dict[str, List[dict]]) -> None:
        """Met a jour les indicateurs a partir de l'etat courant du reseau."""

        etat = reseau.etat()
        vehicules = list(etat["vehicules"].values())
        vitesses = [donnees["vitesse"] for donnees in vehicules]
        vitesse_moyenne = sum(vitesses) / len(vitesses) if vitesses else 0.0
        self.historique_vitesses.append({"temps": temps, "vitesse_moyenne": vitesse_moyenne})

        routes_congestionnees = [
            nom
            for nom, resume in etat["routes"].items()
            if resume["densite"] >= self.congestion_seuil
        ]
        self.historique_congestions.append({"temps": temps, "routes": routes_congestionnees})

        for identifiant in etat["vehicules"].keys():
            self._temps_parcours[identifiant] = self._temps_parcours.get(identifiant, 0.0) + delta_t

        self.historique_mouvements.append({"temps": temps, "mouvements": list(mouvements["mouvements"])})

    def resultats_globaux(self) -> Dict[str, object]:
        """Retourne un resume des statistiques accumulees."""

        vitesse_moyenne_globale = (
            sum(point["vitesse_moyenne"] for point in self.historique_vitesses) / len(self.historique_vitesses)
            if self.historique_vitesses
            else 0.0
        )
        temps_moyen = (
            sum(self._temps_parcours.values()) / len(self._temps_parcours)
            if self._temps_parcours
            else 0.0
        )
        compteur_congestion = Counter()
        for instant in self.historique_congestions:
            compteur_congestion.update(instant["routes"])
        routes_cles = compteur_congestion.most_common()
        return {
            "vitesse_moyenne": vitesse_moyenne_globale,
            "temps_parcours_moyen": temps_moyen,
            "routes_congestionnees": routes_cles,
        }

    def exporter_series(self) -> Dict[str, List[Dict[str, object]]]:
        """Expose les series temporelles pour les modules d'I/O."""

        return {
            "vitesses": list(self.historique_vitesses),
            "congestions": list(self.historique_congestions),
            "mouvements": list(self.historique_mouvements),
        }
