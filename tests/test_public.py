# -*- coding: utf-8 -*-
"""
Mòdul principal de tests.
Agrupa i executa tots els tests del projecte i genera un informe HTML.

Assignatura: Programació per a la Ciència de Dades - PAC4
Autor: Ayany Alvarado Graveran
Data: Gener 2026
"""

import os
import unittest
import getpass
from HTMLTestRunner import HTMLTestRunner
import ex1_loading_tests
import ex2_cleaning_tests
import ex3_plotting_tests
import ex4_analysis_tests


class TestPAC4(unittest.TestCase):
    """
    Suite de tests buida.
    Simplement per agrupar tots els tests en un sol informe.
    """


if __name__ == '__main__':
    loader = unittest.TestLoader()

    # Carreguem els tests
    suite = unittest.TestLoader().loadTestsFromTestCase(TestPAC4)
    suite_loading = loader.loadTestsFromTestCase(
        ex1_loading_tests.TestEx1Loading
    )
    suite_cleaning = loader.loadTestsFromTestCase(
        ex2_cleaning_tests.TestEx2Cleaning
    )
    suite_plotting = loader.loadTestsFromTestCase(
        ex3_plotting_tests.TestEx3Plotting
    )
    suit_analysis = loader.loadTestsFromTestCase(
        ex4_analysis_tests.TestEx4Analysis
    )

    master_suite = unittest.TestSuite([
        suite,
        suite_loading,
        suite_cleaning,
        suite_plotting,
        suit_analysis
    ])

    # Creem la ruta per als informes
    tests_dir = os.path.dirname(__file__)
    reports_dir = os.path.join(tests_dir, "test_reports")
    os.makedirs(reports_dir, exist_ok=True)

    runner = HTMLTestRunner(
        # Utilitzem caràcters HTML per a les vocals amb accents i salts de línia
        title="Informe de Validaci&oacute; PAC4",
        description=(
            "Test autom&agrave;tic d'estructura, c&agrave;rrega, "
            "neteja, visualitzaci&oacute; i an&agrave;lisi.<br>"
            "Autor: Ayany Alvarado Graveran"
        ),
        # Nom de l'usuari que executa els tests
        tested_by=getpass.getuser(),
        output=reports_dir,
        report_name="resultat_pac4",
        open_in_browser=True,
        verbosity=2
    )

    # Executem
    runner.run(master_suite)
