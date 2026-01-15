# -*- coding: utf-8 -*-
"""
Configuració d'installació per al paquet PAC4.

Aquest fitxer permet instal·lar el paquet utilitzant setuptools.

Assignatura: Programació per a la Ciència de Dades - PAC4
Autor: Ayany Alvarado Graveran
Data: Gener 2026
"""

from setuptools import setup, find_packages

setup(
    # Metadades Bàsiques
    name="PAC4_AlvaradoGraveranAyany",
    version="0.1",
    description="Anàlisi del rendiment acadèmic i abandonament universitari a Catalunya",
    url="http://example.com/pac4",
    author="Ayany Alvarado G.",
    author_email="aalvaradogr@uoc.edu",
    
    # Llista de classificadors
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],

    keywords="data analysis visualization pandas numpy matplotlib seaborn",

    # Estructura del codi
    package_dir={"": "src"},
    packages=find_packages(where="src"),

    # Versió de Python
    python_requires=">=3.8",

    # Dependències
    install_requires=[
        "pandas",
        "matplotlib",
        "seaborn",
        "openpyxl",
        "scipy",
        "HTMLTestRunner-rv"
    ],
)