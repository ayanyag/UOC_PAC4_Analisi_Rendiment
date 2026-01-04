# -*- coding: utf-8 -*-
"""
Tests per al mòdul de visualització (Exercici 3).

Assignatura: Programació per a la Ciència de Dades - PAC4
Autor: Ayany Alvarado Graveran
Data: Gener 2026
"""

import sys
import os
# Afegim el directori src al camí per poder importar els mòduls
sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), '../src'))
)

import unittest
import pandas as pd
from src.modules import ex3_plotting as plotting


class TestEx3Plotting(unittest.TestCase):
    def setUp(self):
        # Dades mock per al gràfic
        self.df_clean = pd.DataFrame({
            'Curs Acadèmic': ['19-20', '20-21', '21-22'],
            'Branca': ['Ciències', 'Lletres', 'Enginyeria'],
            'Taxa rendiment': [0.8, 0.85, 0.9],
            '% Abandonament a primer curs': [0.1, 0.15, 0.05]
        })
        
        # Definim el fitxer que esperem
        self.output_file = "src/img/evolucio_AlvaradoGraveranAyany.png"


    def tearDown(self):
        """
        Neteja: S'executa SEMPRE al final.
        Assegura que no deixem fitxers brossa.
        """
        if os.path.exists(self.output_file):
            os.remove(self.output_file)


    def test_plotting(self):
        # Assegurem que el fitxer no existeix abans de la prova
        if os.path.exists(self.output_file):
            os.remove(self.output_file)

        # Cridem la funció de plotting
        plotting.plot_evolution(self.df_clean)

        # Comprovem que el fitxer s'ha creat
        self.assertTrue(
            os.path.exists(self.output_file),
            f"El gràfic no s'ha guardat a {self.output_file}."
        )


if __name__ == '__main__':
    unittest.main()