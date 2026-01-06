# -*- coding: utf-8 -*-
import unittest
import os
import sys
import _mypath
from HTMLTestRunner import HTMLTestRunner
from unittest import loader
import testing_import as testing_import
import ex1_loading_tests
import ex2_cleaning_tests
import ex3_plotting_tests
import ex4_analysis_tests


class TestPAC4(unittest.TestCase):
    """
    Test suite per validar que l'estructura de la PAC4 es correcta.
    """
    def test_imports(self):
        """
        Test per verificar que les funcions s'han importat correctament.
        """
        self.assertTrue(hasattr(testing_import, 'load_dataset'))
        self.assertTrue(hasattr(testing_import, 'get_dataset_path'))
        self.assertTrue(hasattr(testing_import, 'rename_columns'))
        self.assertTrue(hasattr(testing_import, 'perform_cleaning'))
        self.assertTrue(hasattr(testing_import, 'group_data'))
        self.assertTrue(hasattr(testing_import, 'merge_datasets'))
        self.assertTrue(hasattr(testing_import, 'save_plot'))
        self.assertTrue(hasattr(testing_import, 'plot_evolution'))
        self.assertTrue(hasattr(testing_import, 'perform_plotting'))
        self.assertTrue(hasattr(testing_import, 'save_report'))
        self.assertTrue(hasattr(testing_import, 'analyze_dataset'))


if __name__ == '__main__':
    loader = unittest.TestLoader()

    # Carreguem els tests
    suite = unittest.TestLoader().loadTestsFromTestCase(TestPAC4)
    suite_loading = loader.loadTestsFromTestCase(ex1_loading_tests.TestEx1Loading)
    suite_cleaning = loader.loadTestsFromTestCase(ex2_cleaning_tests.TestEx2Cleaning)
    suite_plotting = loader.loadTestsFromTestCase(ex3_plotting_tests.TestEx3Plotting)
    suit_analysis = loader.loadTestsFromTestCase(ex4_analysis_tests.TestEx4Analysis)

    master_suite = unittest.TestSuite([
        suite,
        suite_loading,
        suite_cleaning,
        suite_plotting,
        suit_analysis
    ])

    runner = HTMLTestRunner(
        title="Informe de Validació PAC4 - Ayany Alvarado Graveran",
        description="Test automático de estructura y carga de datos.",
        output="test_reports",
        report_name="resultado_pac4",
        open_in_browser=True
    )

    # Executem
    runner.run(master_suite)
