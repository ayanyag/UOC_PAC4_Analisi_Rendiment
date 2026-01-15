# -*- coding: utf-8 -*-
"""
Mòdul de neteja de dades (Exercici 2).

Aquest mòdul conté les funcions necessàries per homogeneïtzar, netejar,
agrupar i fusionar els datasets de Rendiment i Abandonament escolar.

Assignatura: Programació per a la Ciència de Dades - PAC4
Autor: Ayany Alvarado Graveran
Data: Gener 2026
"""

import pandas as pd


# 2.1. Homogeneïtzació de noms de columnes (Abandonament -> Rendiment).
def rename_columns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Reanomenem les columnes del dataset d'abandonament per garantir la 
    consistència estructural amb el dataset de rendiment.

    Args:
        df (pd.DataFrame): Dataset original d'abandonament amb els noms antics.

    Returns:
        pd.DataFrame: Dataset amb els noms de les columnes normalitzats.
    """
    # Hem analitzat el tipus de dades i valors únics de les columnes per
    # determinar les que cal reanomenar. Hem identificat que la columna 'Tipus
    # de centre' conté la informació equivalent (categorica) a 'Integrat S/N'
    # en el dataset de rendiment acadèmic necessària per a l'agrupació pel que
    # hem aplicat un reanomenament semàntic en lloc de sintàntic.
    column_mapping = {
        'Naturalesa universitat responsable': 'Tipus universitat',
        'Universitat Responsable': 'Universitat',
        'Sexe Alumne': 'Sexe',
        'Tipus de centre': 'Integrat S/N'
    }

    df_new = df.rename(columns=column_mapping)

    return df_new


# 2.2. Funció principal: Eliminació de columnes i orquestració del procés.
def perform_cleaning(
        df_perf: pd.DataFrame,
        df_drop: pd.DataFrame
    ) -> pd.DataFrame:
    """
    Reanomenem, eliminem columnes innecessàries (Universitat, Unitat,
    Crèdits...), convertim tipus de dades i executem l'agrupació i fusió final.

    Args:
        df_perf (pd.DataFrame): DataFrame de rendiment acadèmic.
        df_drop (pd.DataFrame): DataFrame d'abandonament escolar.

    Returns:
        pd.DataFrame: Dataset final netejat i fusionat.
    """
    # Reanomenem les columnes del dataset d'abandonament escolar.
    df_drop = rename_columns(df_drop)

    # Eliminem les columnes innecessàries.
    cols_drop_common = ['Universitat', 'Unitat']
    df_drop = df_drop.drop(columns=cols_drop_common)

    cols_drop_perf = [
        'Universitat',
        'Unitat',
        'Crèdits ordinaris superats',
        'Crèdits ordinaris matriculats'
    ]
    df_perf = df_perf.drop(columns=cols_drop_perf)

    # Agrupem per branca
    df_perf_grouped = group_data(df_perf, 'Taxa rendiment')
    df_drop_grouped = group_data(df_drop, '% Abandonament a primer curs')

    # Unim els dos datasets netejats.
    df_merged = merge_datasets(df_perf_grouped, df_drop_grouped)

    return df_merged


# 2.3. Agrupació de dades per característiques comunes (mitjana per branca).
def group_data(df: pd.DataFrame, target_col: str) -> pd.DataFrame:
    """
    Agrupem les files que comparteixen característiques clau (Branca, Curs,
    etc.), ignorant el nom específic de l'estudi, i calculem la mitjana de la
    mètrica objectiu.

    Args:
        df (pd.DataFrame): DataFrame d'entrada.
        target_col (str): Nom de la columna numèrica a promitjar.

    Returns:
        pd.DataFrame: DataFrame agrupat i reduït.
    """
    group_cols = [
        'Curs Acadèmic',
        'Tipus universitat',
        'Sigles',
        'Tipus Estudi',
        'Branca',
        'Sexe',
        'Integrat S/N'
    ]

    # Agrupem.
    df_grouped = df.groupby(group_cols)[target_col].mean().reset_index()

    return df_grouped


# 2.4. Fusió dels datasets de Rendiment i Abandonament (Inner Join).
def merge_datasets(
        df_perf: pd.DataFrame,
        df_drop: pd.DataFrame
    ) -> pd.DataFrame:
    """
    Fusionem els dos DataFrames netejats mantenint només els registres que 
    coincideixen en ambdós conjunts (intersecció).

    Args:
        df_perf (pd.DataFrame): Dades agrupades de rendiment.
        df_drop (pd.DataFrame): Dades agrupades d'abandonament.

    Returns:
        pd.DataFrame: Dataset final fusionat.
    """
    merge_cols = [
        'Curs Acadèmic',
        'Tipus universitat',
        'Sigles',
        'Tipus Estudi',
        'Branca',
        'Sexe',
        'Integrat S/N'
    ]

    df_merged = pd.merge(
        df_perf,
        df_drop,
        on=merge_cols,
        how='inner'
    )

    return df_merged
