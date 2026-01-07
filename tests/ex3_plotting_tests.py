# -*- coding: utf-8 -*-
# Desactivem les advertències de Pylint per a aquest fitxer.
# Justificació R0801: Permitem duplicació de codi en tests per
# mantenir la claredat i independència de cada test.
# pylint: disable=duplicate-code
"""
Tests per al mòdul de visualització (Exercici 3).

Assignatura: Programació per a la Ciència de Dades - PAC4
Autor: Ayany Alvarado Graveran
Data: Gener 2026
"""

import unittest
import os
import pandas as pd
import matplotlib.pyplot as plt
import _mypath
from src.modules import ex3_plotting as plotting


class TestEx3Plotting(unittest.TestCase):
    """
    Suite de tests per a l'exercici 3: Generació de Gràfics.
    """
    def setUp(self):
        # Dades simulades per al gràfic
        self.df_mock_clean = pd.DataFrame({
            'Curs Acadèmic': [
                '2019-20', '2020-21', '2021-22', '2019-20', '2020-21'
            ],
            'Branca': ['Ciències', 'Ciències', 'Ciències', 'Lletres', 'Lletres'],
            'Taxa rendiment': [0.8, 0.85, 0.9, 0.7, 0.75],
            '% Abandonament a primer curs': [0.15, 0.10, 0.05, 0.20, 0.18]
        })

        # Definim rutes fitxer esperat
        self.img_dir = os.path.join(_mypath.libdir, "src", "img")
        self.expected_file = os.path.join(
            self.img_dir,
            "evolucio_AlvaradoGraveranAyany.png"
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

        test_dummy = os.path.join(self.img_dir, "test_evolucio.png")
        if os.path.exists(test_dummy):
            os.remove(test_dummy)

        # Tornem sempre a la carpeta 'tests'
        os.chdir(self.original_cwd)


    def test_save_plot(self):
        """
        Validem que save_plot escriu al disc correctament.
        """
        fig = plt.figure()
        filename_test = "test_evolucio.png"
        path_test = os.path.join(self.img_dir, filename_test)

        plotting.save_plot(fig, filename_test)

        self.assertTrue(
            os.path.exists(path_test),
            "El fitxer no s'ha creat a: {path_test}.")


    def test_plot_evolution(self):
        """
        Validem que es genera el gràfic complet.
        """
        plotting.plot_evolution(self.df_mock_clean)
        self.assertTrue(os.path.exists(self.expected_file))


    def test_perform_plotting(self):
        """
        Validem l'orquestrador.
        """
        plotting.perform_plotting(self.df_mock_clean)
        self.assertTrue(os.path.exists(self.expected_file))


if __name__ == '__main__':
    unittest.main()
