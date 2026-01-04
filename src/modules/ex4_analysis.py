# -*- coding: utf-8 -*-
"""
Mòdul d'anàlisi de dades (Exercici 4).

Generació d'informes automàtics en format JSON amb estadístiques descriptives,
anàlisi de tendències i rànquing de branques.

Assignatura: Programació per a la Ciència de Dades - PAC4
Autor: Ayany Alvarado Graveran
Data: Gener 2026
"""

import pandas as pd
import json
import os
import numpy as np
from typing import List, Dict, Any
from datetime import datetime
from scipy.stats import pearsonr, linregress


def save_report(
        report_data: Dict[str, Any],
        filename: str = "analisi_estadistic.json"
    ) -> None:
    """
    Desem el diccionari de l'informe generat a la carpeta src/report/.
    Creem el directori si no existeix.

    Args:
        report_data (Dict[str, Any]): Dades de l'informe.
        filename (str): Nom del fitxer de sortida.
    
    Returns:
        None
    """
    # Creem la carpeta per emmagatzemar el report.
    if not os.path.exists("src/report"):
        os.makedirs("src/report", exist_ok=True)

    # Desem l'informe.
    output_path = f"src/report/{filename}"
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(report_data, f, ensure_ascii=False, indent=4)
    

def analyze_dataset(df: pd.DataFrame) -> None:
    """
    Realitzem una anàlisi estadística del dataset i generem un informe JSON.

    Inclou:
    - 4.1 Metadata
    - 4.2 Estadístiques globales
    - 4.3 Anàlisi per Branca
    - 4.4 Rankings

    Args:
        df (pd.DataFrame): DataFrame combinat amb les dades netejades.

    Returns:
        None: Desem l'informe generat a la carpeta src/report.
    """
    # 4.1. Secció Metadata
    analysis_date = datetime.now().strftime("%Y-%m-%d")
    total_records = len(df)
    time_period = sorted(df['Curs Acadèmic'].unique())

    metadata = {
        "fecaha_analisi": analysis_date,
        "num_registros": total_records,
        "periodo_temporal": time_period
    }

    # 4.2. Estadístiques Globals
    # Mitjanes
    mean_drop = df['% Abandonament a primer curs'].mean()
    mean_perf = df['Taxa rendiment'].mean()
    
    # Correlació Pearson
    corr, p_value = pearsonr(
        df['% Abandonament a primer curs'].dropna(),
        df['Taxa rendiment'].dropna()
    )

    global_stats = {
        "abandono_medio": round(mean_drop, 2),
        "rendimiento_medio": round(mean_perf, 2),
        "correlacion_abandono_rendimiento": round(corr, 2)
    }

    # 4.3. Anàlisi per Branca
    analysis_branches = {}
    branches = df['Branca'].unique()

    # Inicialitzem una llista buida per emmagatzemar dades per al rànking
    ranking_data = []

    for branch in branches:
        branch_data = df[df['Branca'] == branch]

        # Estadístiques descriptives bàsiques
        drop_mean = branch_data['% Abandonament a primer curs'].mean()
        drop_std = branch_data['% Abandonament a primer curs'].std()
        
        perf_mean = branch_data['Taxa rendiment'].mean()
        perf_std = branch_data['Taxa rendiment'].std()
        
        # Detecció de tendències temporals        
        branch_by_year = branch_data.groupby('Curs Acadèmic').agg({
            '% Abandonament a primer curs': 'mean'
        }).reset_index()

        years = branch_by_year['Curs Acadèmic'].tolist()
        drop_values = branch_by_year['% Abandonament a primer curs'].tolist()

        slope, intercept, r_value, p_value, std_err = linregress(
            range(len(years)),
            drop_values
        )

        if slope > 0.01:
            drop_trend = "creixent"
        elif slope < -0.01:
            drop_trend = "decreixent"
        else:
            drop_trend = "estable"

        branch_info = {
            "abandono_medio": round(drop_mean, 2),
            "abandono_std": round(drop_std, 2),
            "rendimiento_medio": round(perf_mean, 2),
            "rendimiento_std": round(perf_std, 2),
            "tendencia_abandono": drop_trend
        }

        analysis_branches[branch] = branch_info

        # Afegim les dades per al rànking.
        ranking_data.append({
            "branch": branch,
            "dropout": round(drop_mean, 2),
            "performance": round(perf_mean, 2)
        })

    # 4.4. Rankings
    # Convertim la llista de rànquings en un DataFrame per facilitar el
    # processament.
    df_ranking = pd.DataFrame(ranking_data)

    best_perf = df_ranking.sort_values(
        by='performance', ascending=False
    ).iloc[0]['branch']

    worst_perf = df_ranking.sort_values(
        by='performance', ascending=True
    ).iloc[0]['branch']

    high_drop = df_ranking.sort_values(
        by='dropout', ascending=False
    ).iloc[0]['branch']

    low_drop = df_ranking.sort_values(
        by='dropout', ascending=True
    ).iloc[0]['branch']

    rankings = {
        "mejor_rendimiento": [best_perf],
        "peor_rendimiento": [worst_perf],
        "mayor_abandono": [high_drop],
        "menor_abandono": [low_drop]
    }

    final_report = {
        "metadata": metadata,
        "estadisticas_globales": global_stats,
        "analisis_por_rama": analysis_branches,
        "ranking_ramas": rankings
    }

    save_report(final_report)