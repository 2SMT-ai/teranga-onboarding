
import pandas as pd
import pytest

from src.hello_data import load_csv


def test_load_csv_valid_file(tmp_path):
    """Vérifie le chargement d'un fichier CSV valide."""

    # Créer un fichier CSV temporaire
    csv_file = tmp_path / "test.csv"
    csv_file.write_text("nom,age\nAli,22\nFatou,25\n")

    # Charger le fichier
    df = load_csv(csv_file)

    # Vérifier le résultat
    assert isinstance(df, pd.DataFrame)
    assert len(df) == 2
    assert list(df.columns) == ["nom", "age"]


def test_load_csv_missing_file(tmp_path):
    """Vérifie le comportement avec un fichier inexistant."""

    csv_file = tmp_path / "inexistant.csv"

    with pytest.raises(FileNotFoundError):
        load_csv(csv_file)
