# -*- coding: utf-8 -*-
"""
Mòdul de visualització de dades (Exercici 3).

Generació de gràfics de sèries temporals per analitzar l'evolució de les
mètriques.

Assignatura: Programació per a la Ciència de Dades - PAC4
Autor: Ayany Alvarado Graveran
Data: Gener 2026
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def save_plot(fig, filename: str) -> None:
    """
    Desem la figura al directori src/img creant-lo si no existeix.

    Args:
        fig: Figura de Matplotlib.
        filename (str): Nom del fitxer on desar la figura.

    Returns:
        None
    """
    # Creem la carpeta per emmagatzemar els gràfics.
    if not os.path.exists("src/img"):
        os.makedirs("src/img", exist_ok=True)

    # Desem la figura.
    output_path = f"src/img/{filename}"
    fig.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close(fig)


def plot_evolution(df: pd.DataFrame) -> None:
    """
    Generem dos gràfics de línies (subplots) que mostren l'evolució temporal:
    - Gràfic 1: Evolució del % d'Abandonament per curs acadèmic
    - Gràfic 2: Evolució de la Taxa de Rendiment per curs acadèmic

    Args:
        df (pd.DataFrame): DataFrame combinat amb les dades netejades.
    
    Returns:
        None: Desem els gràfics generats a la carpeta src/img.
    """
    # Configuració de l'estil dels gràfics.
    # Hem optat per utilitzar la llibreria seaborn per a una millor estètica
    # i llegibilitat del codi respecte a matplotlib pur.
    sns.set_style("whitegrid")

    # Creem la figura i els subplots.
    fig, axes = plt.subplots(2, 1, figsize=(14, 10), sharex=True)

    # Gràfic 1: Evolució del % d'Abandonament per curs acadèmic.
    sns.lineplot(
        data=df,
        x='Curs Acadèmic',
        y='% Abandonament a primer curs',
        hue='Branca',
        style='Branca',
        markers=True,
        dashes=False,
        errorbar=None,
        ax=axes[0],
        palette="tab10"
    )

    axes[0].set_title(
        "Evolució del % d'Abandonament per Curs Acadèmic",
        fontsize=14, fontweight='bold'
    )
    axes[0].set_ylabel("% Abandonament", fontsize=12)
    axes[0].legend(title='Branca', bbox_to_anchor=(1.01, 1), loc='upper left')

    # Gràfic 2: Evolució de la Taxa de Rendiment per curs acadèmic.
    sns.lineplot(
        data=df,
        x='Curs Acadèmic',
        y='Taxa rendiment',
        hue='Branca',
        markers=True,
        dashes=False,
        errorbar=None,
        ax=axes[1],
        palette="tab10"
    )

    axes[1].set_title(
        "Evolució de la Taxa de Rendiment per Curs Acadèmic",
        fontsize=14, fontweight='bold'
    )
    axes[1].set_ylabel("Taxa de Rendiment", fontsize=12)
    axes[1].set_xlabel("Curs Acadèmic", fontsize=12)

    if axes[1].get_legend():
        axes[1].get_legend().remove()

    plt.xticks()
    plt.tight_layout()

    # Desem la figura amb els dos gràfics.
    save_plot(fig, "evolucio_AlvaradoGraveranAyany.png")


def perform_plotting(df: pd.DataFrame) -> None:
    """
    Funció principal per generar els gràfics de l'exercici 3.
    
    Coordinem la generació dels gràfics cridant les funcions corresponents.

    Args:
        df (pd.DataFrame): DataFrame combinat amb les dades netejades.

    Returns:
        None
    """
    # Cridem la funció per generar els gràfics d'evolució temporal.
    plot_evolution(df)
