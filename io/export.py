"""Primitives d'export des resultats de simulation."""
from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Dict, List


class Exporteur:
    """Centralise les exports JSON et CSV pour les resultats."""

    def exporter(
        self,
        historique: List[Dict[str, object]],
        series: Dict[str, List[Dict[str, object]]],
        dossier_export: Path,
    ) -> None:
        """Ecrit les fichiers de sortie dans le dossier cible."""

        dossier = Path(dossier_export)
        dossier.mkdir(parents=True, exist_ok=True)
        self._exporter_json(historique, dossier / "historique.json")
        self._exporter_csv(series.get("vitesses", []), dossier / "vitesses.csv")
        self._exporter_congestions(series.get("congestions", []), dossier / "congestions.csv")

    def _exporter_json(self, historique: List[Dict[str, object]], chemin: Path) -> None:
        """Exporte l'historique complet au format JSON."""

        contenu = json.dumps(historique, indent=2)
        chemin.write_text(contenu, encoding="utf-8")

    def _exporter_csv(self, vitesses: List[Dict[str, float]], chemin: Path) -> None:
        """Exporte la serie des vitesses moyennes en CSV."""

        if not vitesses:
            return
        with chemin.open("w", encoding="utf-8", newline="") as fichier:
            writer = csv.writer(fichier)
            writer.writerow(["temps", "vitesse_moyenne"])
            for point in vitesses:
                writer.writerow([point["temps"], point["vitesse_moyenne"]])

    def _exporter_congestions(self, congestions: List[Dict[str, object]], chemin: Path) -> None:
        """Exporte la liste des routes congestionnees par pas de temps."""

        if not congestions:
            return
        with chemin.open("w", encoding="utf-8", newline="") as fichier:
            writer = csv.writer(fichier)
            writer.writerow(["temps", "routes"])
            for point in congestions:
                routes = ",".join(point.get("routes", []))
                writer.writerow([point["temps"], routes])
