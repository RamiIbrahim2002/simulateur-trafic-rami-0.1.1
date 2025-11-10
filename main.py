"""Point d'entree pour lancer la simulation de trafic."""
from __future__ import annotations

from simulateur_trafic.core.simulateur import Simulateur


def main() -> None:
    """Instancie le simulateur et demarre la simulation par defaut."""

    simulateur = Simulateur(seed=42)
    simulateur.lancer_simulation(n_tours=60, delta_t=60)
    rapport = simulateur.rapport()
    print("Statistiques globales :", rapport["statistiques"])


if __name__ == "__main__":
    main()
