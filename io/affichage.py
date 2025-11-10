"""Fonctions d'affichage console et graphique pour la simulation."""
from __future__ import annotations

import math
from pathlib import Path
from typing import Dict, List

try:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
except ImportError:  # Matplotlib peut etre indisponible pendant certains tests.
    plt = None


class GestionnaireAffichage:
    """Regroupe les sorties console et graphiques."""

    def afficher_console(self, instantane: Dict[str, object]) -> None:
        """Affiche un message court resument l'etat courant."""

        temps = instantane["temps"]
        etat = instantane["etat"]
        vehicules = list(etat["vehicules"].values())
        vitesses = [info["vitesse"] for info in vehicules]
        vitesse_moyenne = sum(vitesses) / len(vitesses) if vitesses else 0.0
        densites = {nom: route_info["densite"] for nom, route_info in etat["routes"].items()}
        route_pointe = max(densites, key=densites.get) if densites else "NA"
        densite_max = densites.get(route_pointe, 0.0) if densites else 0.0
        print(
            f"[t={temps:6.0f}s] vitesse_moyenne={vitesse_moyenne:5.2f} m/s | "
            f"route la plus dense={route_pointe} ({densite_max:.4f})"
        )

    def tracer_vitesses(self, serie: List[Dict[str, float]], dossier_export: Path) -> None:
        """Trace l'evolution de la vitesse moyenne et sauvegarde un PNG."""

        if plt is None or not serie:
            return
        dossier_export = Path(dossier_export)
        dossier_export.mkdir(parents=True, exist_ok=True)
        temps = [point["temps"] for point in serie]
        vitesses = [point["vitesse_moyenne"] for point in serie]
        max_vitesse = max(vitesses) if vitesses else 0.0
        limite_superieure = math.ceil(max_vitesse)
        fig, ax = plt.subplots(figsize=(8, 4))
        ax.plot(temps, vitesses, marker="o")
        ax.set_title("Evolution de la vitesse moyenne")
        ax.set_xlabel("Temps (s)")
        ax.set_ylabel("Vitesse (m/s)")
        ax.set_ylim(bottom=0, top=limite_superieure + 1)
        ax.grid(True, linestyle="--", alpha=0.4)
        fig.tight_layout()
        chemin = dossier_export / "vitesses_moyennes.png"
        fig.savefig(chemin, dpi=150)
        plt.close(fig)
