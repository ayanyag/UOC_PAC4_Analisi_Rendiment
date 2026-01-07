# -*- coding: utf-8 -*-
# Desactivem les advertències de Pylint per a aquest fitxer.
# Justificació R0801: Permitem duplicació de codi en tests per
# mantenir la claredat i independència de cada test.
# pylint: disable=duplicate-code
"""
Tests per al mòdul de càrrega de dades (Exercici 1).

Assignatura: Programació per a la Ciència de Dades - PAC4
Autor: Ayany Alvarado Graveran
Data: Gener 2026
"""

import os
import unittest
import pandas as pd
import _mypath
from src.modules import ex1_loading as loading


class TestEx1Loading(unittest.TestCase):
    """
    Suite de tests per a l'exercici 1: Càrrega de dades.
    Utilitza dades fictícies per validar la lògica de carrega del dataset.
    """
    def setUp(self):
        """
        Creem un DataFrame amb dades simulades (fixtures) per a les proves
        amb dades ficticies que simulen l'estructura real esperada del dataset.
        """
        # Dades simulades
        self.df_mock = pd.DataFrame({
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


    def test_get_dataset_path(self):
        """
        Validem quan passem una ruta explicita
        """
        expected_path = "data/rendiment_estudiants.xlsx"
        result = loading.get_dataset_path(expected_path)
        self.assertEqual(
            result, expected_path,
            "Hauria de retornar la mateixa ruta entrada."
        )
        self.assertIsInstance(result, str)


    def test_load_dataset(self):
        """
        Validem la càrrega correcta i els casos d'error.
        """
        # Utilitzem un fitxer que sabem que existeix amb _mypath per indicar
        # la ruta relativa.
        path_real = os.path.join(
            _mypath.libdir,
            "data",
            "rendiment_estudiants.xlsx"
        )
        df = loading.load_dataset(path_real)
        self.assertIsNotNone(df)
        self.assertFalse(df.empty, "El Excel no hauria d'estar buit.")
        self.assertIsInstance(df, pd.DataFrame)

        # Validem en cas de ruta incorrecta
        df_error = loading.load_dataset("non_existent_file.xlsx")
        self.assertTrue(
            df_error.empty,
            "Hauria de retornar un DF buit si falla."
        )


    def test_perform_eda(self):
        """
        Validem que l'exploració es fa correctament.
        """
        loading.perform_eda(self.df_mock)


if __name__ == '__main__':
    unittest.main()
