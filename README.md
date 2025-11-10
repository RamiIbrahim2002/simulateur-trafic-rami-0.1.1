# simulateur_trafic

Simulateur modulaire de trafic routier permettant de modeliser un reseau de routes, de faire circuler des vehicules et d'analyser les indicateurs cles (vitesses moyennes, congestions, temps de parcours).

## Installation (apres publication)

```bash
pip install simulateur-trafic-rami
```

Pour tester localement via le code source :

```bash
python -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

## Utilisation rapide

```python
from simulateur_trafic import Simulateur

simulateur = Simulateur(seed=42)
simulateur.lancer_simulation(n_tours=60, delta_t=60)
print(simulateur.rapport()["statistiques"])
```

Le simulateur charge par defaut une configuration d'exemple embarquee. Vous pouvez fournir votre propre fichier JSON via `Simulateur(fichier_config="mon_reseau.json")`.

## Developpement

- Lancer la suite de tests :
  ```bash
  python -m pytest simulateur_trafic/tests
  ```
- Mesurer la couverture :
  ```bash
  python -m pytest --cov=simulateur_trafic --cov-report=term-missing
  ```

## Packaging

Le projet utilise `pyproject.toml` et setuptools. Pour generer les artefacts de distribution :

```bash
python -m pip install build twine
python -m build
python -m twine check dist/*
```

Pour publier sur TestPyPI :

```bash
twine upload --repository testpypi dist/*
```

Ensuite, installez depuis TestPyPI dans un environnement propre :

```bash
pip install --index-url https://test.pypi.org/simple --extra-index-url https://pypi.org/simple simulateur-trafic-rami
```
