# -*- coding: utf-8 -*-
"""
Tests per al mòdul de Neteja de Dades (Exercici 2).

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
from src.modules import ex2_cleaning as cleaning


class TestEx2Cleaning(unittest.TestCase):
    def setUp(self):
        """
        Creem dos DataFrames temporals per a les proves amb dades ficticies
        que simulen l'estructura real.
        """
        # Dades de rendiment simulades
        self.df_perf = pd.DataFrame({
            'Curs Acadèmic': ['19-20', '19-20'],
            'Tipus universitat': ['PÚBLICA', 'PÚBLICA'],
            'Universitat': ['UNIVERSITAT DE BARCELONA', 'UNIVERSITAT DE BARCELONA'], 
            'Sigles': ['UB', 'UB'],
            'Unitat': ["FACULTAT 1", "FACULTAT 1"],
            'Tipus Estudi': ['grau', 'grau'],
            'Branca': ['Ciències', 'Ciències'],
            'Codi Estudi': ['101', '101'],
            'Estudi': ['Grau en Física', 'Grau en Física'],
            'Sexe': ['Dona', 'Dona'],
            'Integrat S/N': ['Integrat', 'Integrat'],
            'Taxa rendiment': [0.8, 0.9],
            'Crèdits ordinaris superats': [100, 120], 
            'Crèdits ordinaris matriculats': [120, 140]
        })

        # Dades d'abandonament simulades
        self.df_drop = pd.DataFrame({
            'Curs Acadèmic': ['19-20', '19-20'],
            'Naturalesa universitat responsable': ['PÚBLICA', 'PÚBLICA'],
            'Universitat Responsable': ['UNIVERSITAT DE BARCELONA', 'UNIVERSITAT DE BARCELONA'],
            'Sigles': ['UB', 'UB'],
            'Unitat': ["FACULTAT 1", "FACULTAT 1"],
            'Tipus Estudi': ['grau', 'grau'],
            'Branca': ['Ciències', 'Ciències'],
            'Estudi': ['Grau en Física', 'Grau en Física'],
            'Sexe Alumne': ['Dona', 'Dona'],
            'Tipus de centre': ['Integrat', 'Integrat'],
            '% Abandonament a primer curs': [0.1, 0.2]
        })


    def test_clean_performance_data(self):
        """
        Verifica la lògica completa: neteja, agrupació i fusió.
        """
        # Executem la funció
        df_test = cleaning.perform_cleaning(self.df_perf, self.df_drop)

        # Verifiquem que el DataFrame resultant no està buit
        self.assertFalse(
            df_test.empty, "El DataFrame resultant no hauria d'estar buit."
        )

        # Verifiquem que les columnes esperades existeixen
        expected_cols = [
            'Curs Acadèmic', 
            'Branca', 
            'Taxa rendiment', 
            '% Abandonament a primer curs'
        ]
        for col in expected_cols:
            self.assertIn(col, df_test.columns, f"Falta la columna {col}")

        # Verifiquem que les columnes eliminades no existeixen
        forbidden_cols = [
            'Universitat',
            'Universitat Responsable',
            'Unitat',
            'Crèdits ordinaris matriculats'
        ]
        for col in forbidden_cols:
            self.assertNotIn(
                col, df_test.columns, f"La columna {col} no hauria d'estar")

        # Verifiquem que l'agrupació s'ha fet correctament
        # Pel fitxer de test generat, només hi ha una combinació única de
        # Branca i Curs Acadèmic
        fila_test = df_test[
            (df_test['Branca'] == 'Ciències') & 
            (df_test['Curs Acadèmic'] == '19-20')
        ]

        self.assertEqual(
            len(df_test), 1, "L'agrupació no s'ha realitzat correctament."
        )

        # Verifiquem els valors mitjans calculats
        perf_test = fila_test['Taxa rendiment'].values[0]
        drop_test = fila_test['% Abandonament a primer curs'].values[0]

        # (0.8 + 0.9) / 2 = 0.85
        self.assertAlmostEqual(perf_test, 0.85, places=2)

        # (0.1 + 0.2) / 2 = 0.15
        self.assertAlmostEqual(drop_test, 0.15, places=2)


if __name__ == '__main__':
    unittest.main()