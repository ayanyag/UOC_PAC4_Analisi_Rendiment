# -*- coding: utf-8 -*-
"""
Mòdul d'Entrada/Sortida (I/O) (Exercici 1).

Gestionem la selecció de fitxers, la càrrega de dades i l'exploració bàsica.

Aquest mòdul actua com a interfície entre l'usuari/sistema de fitxers i el
programa.

Assignatura: Programació per a la Ciència de Dades - PAC4
Autor: Ayany Alvarado Graveran
Data: Gener 2026
"""

from typing import Optional
import pandas as pd


def get_dataset_path(user_path: Optional[str] = None) -> str:
    """
    Determinem la ruta del fitxer a carregar. Utilitzem rutes relatives
    assumint execució des del directori arrel del projecte.

    Si rebem 'user_path' i és vàlid, l'utilitzem. Si no, mostrem un menú
    interactiu a l'usuari per triar entre els datasets disponibles.

    Args:
        user_path (Optional[str]): Ruta al fitxer (opcional).

    Returns:
        str: La ruta absoluta o relativa al fitxer seleccionat.
    """
    # Rutes relatives.
    default_paths = {
        "1": "data/rendiment_estudiants.xlsx",
        "2": "data/taxa_abandonament.xlsx",
    }

    # Si ens passen la ruta per argument, la tornem directament.
    if user_path:
        return user_path

    # Menú interactiu per seleccionar dataset en cas de que no ens donin la
    # ruta per argument.
    print(
        "Datasets disponibles: 1 - Rendiment Estudiants, 2 - Taxa Abandonament"
    )
    choice = input("Introdueix '1' o '2': ").strip()

    # Validem la ruta segons la selecció de l'usuari.
    path = default_paths.get(choice)

    if path:
        return path
    else:
        print(f"Error: L'opció '{choice}' no és vàlida. Heu de triar '1' o '2'.")
        return ""


def load_dataset(file_path: str) -> pd.DataFrame:
    """
    Carreguem el fitxer especificat en un DataFrame de Pandas.
    Gestionem els errors de fitxer no trobat o altres problemes de lectura.

    Args:
        file_path (str): Ruta al fitxer a carregar.

    Returns:
        pd.DataFrame: DataFrame amb les dades carregades o buit si hi ha error.
    """
    # Si es proporciona una ruta invalida, retornem un DataFrame buit.
    if not file_path:
        return pd.DataFrame()
    
    try:
        # Intentem carregar el fitxer Excel.
        df: pd.DataFrame = pd.read_excel(file_path)
        return df
    
    except FileNotFoundError:
        print(f"ERROR: No s'ha trobat el fitxer a '{file_path}'.")
        return pd.DataFrame()


def perform_eda(df: pd.DataFrame) -> None:
    """
    Realitzem una exploració bàsica del DataFrame i imprimim informació
    rellevant. Mostrem:
    - Les primeres 5 files.
    - Els noms de les columnes.
    - Informació general del DataFrame.

    Args:
        df (pd.DataFrame): DataFrame a explorar.

    Returns:
        None
    """
    if df.empty:
        print("El DataFrame està buit.")
        return

    # Mostrem les primeres 5 files.
    print("\n--- 1. Primeres 5 files ---")
    print(df.head())

    # Mostrem les columnes (Noms de les variables).
    print("\n--- 2. Columnes del DataFrame ---")
    print(list(df.columns))

    # Mostrem la informació general del DataFrame.
    print("\n--- 3. Informació General ---")
    df.info()