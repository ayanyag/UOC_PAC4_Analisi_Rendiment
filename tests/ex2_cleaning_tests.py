# -*- coding: utf-8 -*-
# Desactivem les advertències de Pylint per a aquest fitxer.
# Justificació R0801: Permitem duplicació de codi en tests per
# mantenir la claredat i independència de cada test.
# pylint: disable=duplicate-code
"""
Tests per al mòdul de Neteja de Dades (Exercici 2).

Assignatura: Programació per a la Ciència de Dades - PAC4
Autor: Ayany Alvarado Graveran
Data: Gener 2026
"""

import unittest
import pandas as pd
from src.modules import ex2_cleaning as cleaning


class TestEx2Cleaning(unittest.TestCase):
    """
    Suite de tests per a l'exercici 2: Neteja de Dades.
    Utilitza dades fictícies per validar la lògica de neteja,
    agrupació i fusió de datasets.
    """
    def setUp(self):
        """
        Creem dos DataFrames amb dades simulades (fixtures) per a les proves
        amb dades ficticies que simulen l'estructura real esperada del dataset.
        """
        # Dades de rendiment simulades
        self.df_perf_mock = pd.DataFrame({
            'Curs Acadèmic': ['19-20', '19-20'],
            'Tipus universitat': ['PÚBLICA', 'PÚBLICA'],
            'Universitat': [
                'UNIVERSITAT DE BARCELONA', 'UNIVERSITAT DE BARCELONA'
            ],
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
        self.df_drop_mock = pd.DataFrame({
            'Curs Acadèmic': ['19-20', '19-20'],
            'Naturalesa universitat responsable': ['PÚBLICA', 'PÚBLICA'],
            'Universitat Responsable': [
                'UNIVERSITAT DE BARCELONA', 'UNIVERSITAT DE BARCELONA'
            ],
            'Sigles': ['UB', 'UB'],
            'Unitat': ["FACULTAT 1", "FACULTAT 1"],
            'Tipus Estudi': ['grau', 'grau'],
            'Branca': ['Ciències', 'Ciències'],
            'Estudi': ['Grau en Física', 'Grau en Física'],
            'Sexe Alumne': ['Dona', 'Dona'],
            'Tipus de centre': ['Integrat', 'Integrat'],
            '% Abandonament a primer curs': [0.1, 0.2]
        })


    def test_rename_columns(self):
        """
        Verifica que la renombració de columnes funciona correctament.
        """
        # Renombrem les columnes
        df_perf_mock_renamed = cleaning.rename_columns(self.df_perf_mock)
        df_drop_mock_renamed = cleaning.rename_columns(self.df_drop_mock)

        # Validació (Asserts)
        # Verifiquem que la columna antiga no hi és
        self.assertNotIn(
            'Sexe Alumne',
            df_drop_mock_renamed.columns,
            "La columna 'Sexe Alumne' encara existeix després de renombrar."
        )
        # Verifiquem que les columnes s'han renombrat correctament
        self.assertIn(
            'Sexe',
            df_perf_mock_renamed.columns,
            "La columna 'Sexe' no s'ha renombrat correctament."
        )
        self.assertIn(
            'Tipus universitat',
            df_drop_mock_renamed.columns,
            "La columna 'Tipus universitat' no s'ha renombrat correctament."
        )
        # Verifiquem que la quantitat de columnes és la mateixa
        self.assertEqual(
            len(self.df_drop_mock.columns),
            len(df_drop_mock_renamed.columns),
            "El nombre de columnes ha canviat després de renombrar."
        )


    def test_perform_cleaning(self):
        """
        Verifica la lògica completa: neteja, agrupació i fusió.
        """
        # Executem la funció
        df_test_mock = cleaning.perform_cleaning(
            self.df_perf_mock,
            self.df_drop_mock
        )

        # Verifiquem que les columnes eliminades no existeixen
        forbidden_cols = [
            'Universitat',
            'Universitat Responsable',
            'Unitat',
            'Crèdits ordinaris matriculats'
        ]
        for col in forbidden_cols:
            self.assertNotIn(
                col,
                df_test_mock.columns,
                f"La columna {col} no hauria d'estar"
            )

        self.assertEqual(
            len(df_test_mock),
            1,
            "L'agrupació no s'ha realitzat correctament."
        )

        # Verifiquem la mitjana matemàtica
        self.assertAlmostEqual(
            df_test_mock['Taxa rendiment'].values[0],
            0.85,
            places=2
        )


    def test_group_data(self):
        """
        Validem que l'agrupació redueix la dimensionalitat.
        """
        df_grouped_mock = cleaning.group_data(
            self.df_perf_mock,
            'Taxa rendiment'
        )

        # el resultat ha de tenir menys files que l'original
        self.assertLess(len(df_grouped_mock), len(self.df_perf_mock))


    def test_merge_datasets(self):
        """
        Validem la lògica del join. 
        """
        # Preparem les dades per validar la funció.
        df_drop_mock_renamed = cleaning.rename_columns(self.df_drop_mock)
        df_perf_mock_grouped = cleaning.group_data(
            self.df_perf_mock,
            'Taxa rendiment'
        )
        df_drop_mock_grouped = cleaning.group_data(
            df_drop_mock_renamed,
            '% Abandonament a primer curs'
        )

        df_mock_merged = cleaning.merge_datasets(
            df_perf_mock_grouped,
            df_drop_mock_grouped
        )

        # Validació d'integritat:
        self.assertEqual(
            len(df_mock_merged),
            1,
            "El merge hauria de trobrar una coincidència"
        )
        # Validació d'estructura:
        self.assertIn('Taxa rendiment', df_mock_merged.columns)
        self.assertIn('% Abandonament a primer curs', df_mock_merged.columns)
        # Verifiquem que els valors de mitjana.
        self.assertAlmostEqual(df_mock_merged['Taxa rendiment'].iloc[0], 0.85)
        self.assertAlmostEqual(
            df_mock_merged['% Abandonament a primer curs'].iloc[0],
            0.15
        )


if __name__ == '__main__':
    unittest.main()
