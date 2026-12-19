
# Teranga Onboarding

## Objectif
Projet d'onboarding Teranga AI : exploration d'un fichier CSV avec Pandas.
Le script affiche les dimensions, les types, les valeurs manquantes et les 5 premières lignes.

## Installation
```bash
git clone <URL_DU_REPOSITORY>
cd teranga-onboarding
python3 -m venv .venv
source .venv/bin/activate
pip install pandas pytest ruff python-dotenv
```

## Exécution
Télécharger le dataset Iris dans `data/iris.csv`, puis lancer :
```bash
python src/hello_data.py data/iris.csv
```

## Tests
Exécuter les tests automatisés :
```bash
pytest -v
```

## Qualité du code
Vérifier le code avec Ruff :
```bash
ruff check .
```
