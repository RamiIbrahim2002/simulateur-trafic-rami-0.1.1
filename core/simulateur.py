"""Module principal de simulation du trafic routier."""
from __future__ import annotations

from importlib import resources
from pathlib import Path
from random import Random
from typing import Dict, List, Optional

from ..models.reseau import ReseauRoutier
from .analyseur import Analyseur


class Simulateur:
    """Orchestre le reseau routier, l'analyse et les sorties."""

    def __init__(
        self,
        fichier_config: str | Path | None = None,
        seed: Optional[int] = None,
        analyseur: Optional[Analyseur] = None,
    ) -> None:
        self.fichier_config = self._resoudre_config(fichier_config)
        self.reseau = ReseauRoutier.depuis_fichier(self.fichier_config)
        self.analyseur = analyseur or Analyseur()
        self.rng = Random(seed)
        self.historique: List[Dict[str, object]] = []
        self._afficheur = None
        self._exporteur = None

    def lancer_simulation(
        self,
        n_tours: int,
        delta_t: float,
        afficher_console: bool = True,
        tracer_graphiques: bool = True,
        exporter_resultats: bool = True,
        dossier_export: str | Path = "data",
    ) -> None:
        """Lance la simulation pour n_tours iterations de delta_t secondes."""

        dossier_export = Path(dossier_export)
        for tour in range(n_tours):
            temps = tour * delta_t
            mouvements = self.reseau.mettre_a_jour(delta_t, self.rng)
            self.analyseur.analyser(temps, self.reseau, delta_t, mouvements)
            instantane = {
                "temps": temps,
                "etat": self.reseau.etat(),
                "mouvements": mouvements["mouvements"],
            }
            self.historique.append(instantane)
            if afficher_console:
                self._afficher_etape(instantane)
        if tracer_graphiques:
            self._generer_graphiques(dossier_export)
        if exporter_resultats:
            self._exporter_resultats(dossier_export)

    def _afficher_etape(self, instantane: Dict[str, object]) -> None:
        """Affiche sur la console une synthese de l'etape courante."""

        if self._afficheur is None:
            from ..io.affichage import GestionnaireAffichage

            self._afficheur = GestionnaireAffichage()
        self._afficheur.afficher_console(instantane)

    def _generer_graphiques(self, dossier_export: Path) -> None:
        """Genere des graphiques de suivi si le backend graphique est disponible."""

        if self._afficheur is None:
            from ..io.affichage import GestionnaireAffichage

            self._afficheur = GestionnaireAffichage()
        self._afficheur.tracer_vitesses(self.analyseur.exporter_series()["vitesses"], dossier_export)

    def _exporter_resultats(self, dossier_export: Path) -> None:
        """Exporte les resultats de simulation au format CSV et JSON."""

        if self._exporteur is None:
            from ..io.export import Exporteur

            self._exporteur = Exporteur()
        self._exporteur.exporter(self.historique, self.analyseur.exporter_series(), dossier_export)

    def rapport(self) -> Dict[str, object]:
        """Retourne un resume complet de la simulation."""

        resultat = {
            "historique": list(self.historique),
            "statistiques": self.analyseur.resultats_globaux(),
        }
        return resultat

    def _resoudre_config(self, fichier_config: str | Path | None) -> Path:
        """Determine le chemin utilisable pour la configuration de reseau."""

        candidats: list[Path] = []
        if fichier_config is not None:
            candidat = Path(fichier_config)
            if candidat.exists():
                return candidat
            if not candidat.is_absolute():
                base = Path(__file__).resolve().parents[1]
                candidats.append(base / candidat)
                candidats.append(Path.cwd() / candidat)
            else:
                candidats.append(candidat)
            for possibility in candidats:
                if possibility.exists():
                    return possibility
            ressource_cible = str(candidat)
            if candidat.is_absolute():
                ressource_cible = candidat.name
            package_path = resources.files("simulateur_trafic").joinpath(ressource_cible)
        else:
            package_path = resources.files("simulateur_trafic.data").joinpath("config_reseau.json")
        with resources.as_file(package_path) as concrete:
            return Path(concrete)
