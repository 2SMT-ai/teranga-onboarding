
# Teranga Onboarding

## Objectif
Projet d'onboarding Teranga AI : exploration d'un fichier CSV avec Pandas.
Le script affiche les dimensions, les types, les valeurs manquantes et les 5 premières lignes.

## Installation
```bash
git clone https://github.com/2SMT-ai/teranga-onboarding.git
cd teranga-onboarding
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Exécution
Pour lancer :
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
