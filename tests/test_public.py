# -*- coding: utf-8 -*-
"""
Mòdul principal de tests.
Agrupa i executa tots els tests del projecte i genera un informe HTML.

Assignatura: Programació per a la Ciència de Dades - PAC4
Autor: Ayany Alvarado Graveran
Data: Gener 2026
"""

import unittest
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

    runner = HTMLTestRunner(
        # Utilitzem caràcters HTML per a les vocals amb accents i salts de línia
        title="Informe de Validaci&oacute; PAC4",
        description=(
            "Autor: Ayany Alvarado Graveran<br>"
            "Test autom&agrave;tic d'estructura, c&agrave;rrega, "
            "neteja, visualitzaci&oacute; i an&agrave;lisi."
        ),
        output="test_reports",
        report_name="resultat_pac4",
        open_in_browser=True
    )

    # Executem
    runner.run(master_suite)
