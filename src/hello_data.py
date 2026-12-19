
"""
Script d'exploration d'un fichier CSV.
Projet : Teranga AI - Ticket #001
"""

import argparse
from pathlib import Path

import pandas as pd


def load_csv(file_path: str | Path) -> pd.DataFrame:
    """Charge un fichier CSV et retourne un DataFrame."""
    return pd.read_csv(file_path)


def explore_data(df: pd.DataFrame) -> None:
    """Affiche les principales informations du dataset."""

    # Nombre de lignes et de colonnes
    rows, columns = df.shape

    print("\n========== EXPLORATION DU DATASET ==========")

    print(f"\nNombre de lignes : {rows}")
    print(f"Nombre de colonnes : {columns}")

    # Types des colonnes
    print("\n========== TYPES DES COLONNES ==========")
    print(df.dtypes)

    # Valeurs manquantes
    print("\n========== VALEURS MANQUANTES ==========")
    print(df.isnull().sum())

    # Cinq premières lignes
    print("\n========== APERÇU DES DONNÉES ==========")
    print(df.head())


def main() -> None:
    """Point d'entrée du programme."""

    parser = argparse.ArgumentParser(
        description="Exploration d'un fichier CSV."
    )

    parser.add_argument(
        "csv_path",
        help="Chemin vers le fichier CSV à analyser."
    )

    args = parser.parse_args()

    try:
        df = load_csv(args.csv_path)
        explore_data(df)

    except FileNotFoundError:
        print(f"Erreur : fichier introuvable : {args.csv_path}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
