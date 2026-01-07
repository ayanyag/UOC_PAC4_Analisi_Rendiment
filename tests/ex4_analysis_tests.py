# -*- coding: utf-8 -*-
# Desactivem les advertències de Pylint per a aquest fitxer.
# Justificació R0801: Permitem duplicació de codi en tests per
# mantenir la claredat i independència de cada test.
# pylint: disable=duplicate-code
"""
Tests per al mòdul d'Anàlisi (Exercici 4).
Verifica la generació de l'informe JSON i els càlculs estadístics.

Assignatura: Programació per a la Ciència de Dades - PAC4
Autor: Ayany Alvarado Graveran
Data: Gener 2026
"""

import os
import json
import unittest
import pandas as pd
import _mypath
from src.modules import ex4_analysis as analysis


class TestEx4Analysis(unittest.TestCase):
    """
    Suite de tests per a l'exercici 4: Generació de JSON.
    """
    def setUp(self):
        # Dades simulades per a l'analisi
        self.df_mock_clean = pd.DataFrame({
            'Curs Acadèmic': [
                '2019-20', '2020-21', '2021-22', '2019-20', '2020-21'
            ],
            'Branca': ['Ciències', 'Ciències', 'Ciències', 'Lletres', 'Lletres'],
            'Taxa rendiment': [0.8, 0.85, 0.9, 0.7, 0.75],
            '% Abandonament a primer curs': [0.15, 0.10, 0.05, 0.20, 0.18]
        })

        # Definim rutes fitxer esperat
        self.report_dir = os.path.join(_mypath.libdir, "src", "report")
        self.expected_file = os.path.join(
            self.report_dir, "analisi_estadistic.json"
        )

        # Ens movem a l'arrel del projecte per a tots els tests
        self.original_cwd = os.getcwd()
        os.chdir(_mypath.libdir)


    def tearDown(self):
        """
        Neteja: S'executa SEMPRE al final.
        Assegura que no deixem fitxers brossa.
        """
        if os.path.exists(self.expected_file):
            os.remove(self.expected_file)

        test_dummy = os.path.join(self.report_dir, "test_analisi.json")
        if os.path.exists(test_dummy):
            os.remove(test_dummy)

        # Tornem sempre a la carpeta 'tests'
        os.chdir(self.original_cwd)


    def test_save_report(self):
        """
        Validem que save_report genera un fitxer JSON vàlid.
        """
        filename = "test_analisi.json"
        path_test = os.path.join(self.report_dir, filename)

        # Passem un diccionari de prova
        dummy_data = {
            "resum": "Dades de prova",
            "valors": [1, 2, 3],
            "estat": "Correcte"
        }

        analysis.save_report(dummy_data, filename)
        self.assertTrue(
            os.path.exists(path_test),
            "El fitxer JSON no s'ha creat."
        )

        # Intentem llegir-lo per veure si és un JSON real.
        with open(path_test, 'r', encoding='utf-8') as f:
            data = json.load(f)
        self.assertIsInstance(
            data, (list, dict), "El contingut no és un JSON vàlid."
        )


    def test_analyze_dataset(self):
        """
        Validem l'anàlisi estadística i la generació de l'informe.
        """
        # Cridem la funció d'anàlisi
        analysis.analyze_dataset(self.df_mock_clean)

        # Validacions
        self.assertTrue(
            os.path.exists(self.expected_file),
            f"No s'ha trobat l'informe final a {self.expected_file}"
        )


if __name__ == '__main__':
    unittest.main()
