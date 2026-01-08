# -*- coding: utf-8 -*-
"""
Punt d'entrada principal del programa.

Gestionem els arguments de línia de comandes i executem els exercicis.

Assignatura: Programació per a la Ciència de Dades - PAC4
Autor: Ayany Alvarado Graveran
Data: Gener 2026
"""

# Desactivem la comprovació de noms de mòduls per Pylint.
# Justificació C0103: Pylint interpreta la ruta 'src/main.py' en Windows com un
# nom de mòdul invàlid quan s'executa des de l'arrel.
# pylint: disable=invalid-name

import argparse
import pandas as pd

# Desactivem la comprovació d'importacions per Pylint.
# Justificació E0401: Pylint no reconeix els mòduls personalitzats dins de
# 'src/modules'.
# pylint: disable=import-error
from modules import ex1_loading as loading
from modules import ex2_cleaning as cleaning
from modules import ex3_plotting as plotting
from modules import ex4_analysis as analysis


def main() -> None:
    """
    Funció principal.

    Coordinem de la càrrega, neteja i anàlisi segons l'argument -ex.

    Args:
        None: Gestiona els arguments internament via argparse.

    Returns:
        None
    """
    # Configurem de l'analitzador d'arguments.
    parser = argparse.ArgumentParser(
        description="PAC4: Rendiment dels estudiants universitaris a Catalunya."
    )

    parser.add_argument(
        '-ex', '--exercise',
        type=int,
        choices=[1, 2, 3, 4, 5],
        help="Número de l'exercici (1-4). El 5 o buit executa tots.",
        required=False,
        default=5
    )

    args = parser.parse_args()

    # Variables per emmagatzemar els DataFrames entre exercicis.
    df_perf = pd.DataFrame()
    df_drop = pd.DataFrame()
    df_merged = pd.DataFrame()

    # ---------------------------------------------------------
    # EXERCICI 1: Exploració
    # Executem si triem 1 o si triem 5 (tots)
    # ---------------------------------------------------------
    if args.exercise in [1, 5]:
        print("Executant Exercici 1: Exploració de dades...")

        if args.exercise == 5:
            print("--- Dataset 1: Rendiment ---")
            temp_df_perf = loading.load_dataset(
                "data/rendiment_estudiants.xlsx"
            )
            loading.perform_eda(temp_df_perf)

            print("-" * 30)

            print("--- Dataset 2: Abandonament ---")
            temp_df_drop = loading.load_dataset(
                "data/taxa_abandonament.xlsx"
            )
            loading.perform_eda(temp_df_drop)

        else:
            file_path = loading.get_dataset_path()
            df = loading.load_dataset(file_path)
            if not df.empty:
                loading.perform_eda(df)
            else:
                print("No s'ha pogut carregar cap dataset.")

    # ---------------------------------------------------------
    # EXERCICI 2: Netejatge de dades i fusió
    # Bloc comú. Executem si triem 2, 3, 4 o 5 (tots)
    # Necessari per preparar les dades per als següents exercicis.
    # ---------------------------------------------------------
    if args.exercise in [2, 3, 4, 5]:
        if args.exercise in [2, 5]:
            print("Executant Exercici 2: Netejatge de dades...")
        else:
            print("Carregant i procesant dades necessàries...")

        df_perf = loading.load_dataset("data/rendiment_estudiants.xlsx")
        df_drop = loading.load_dataset("data/taxa_abandonament.xlsx")

        df_merged = cleaning.perform_cleaning(df_perf, df_drop)

    # ---------------------------------------------------------
    # EXERCICI 3: Visualització de dades
    # Executem si triem 3 o si triem 5 (tots)
    # ---------------------------------------------------------
    if args.exercise in [3, 5]:
        print("Executant Exercici 3: Visualització de dades...")

        plotting.perform_plotting(df_merged)

    # ---------------------------------------------------------
    # EXERCICI 4: Anàlisi estadística
    # Executem si triem 4 o si triem 5 (tots)
    # ---------------------------------------------------------
    if args.exercise in [4, 5]:
        print("Executant Exercici 4: Anàlisi estadística...")

        analysis.analyze_dataset(df_merged)


if __name__ == "__main__":
    main()
