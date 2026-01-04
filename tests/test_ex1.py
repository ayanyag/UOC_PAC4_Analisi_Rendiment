# -*- coding: utf-8 -*-
"""
Tests per al mòdul d'Entrada/Sortida (I/O) (Exercici 1).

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
from src.modules import ex1_loading as loading


class TestEx1Loading(unittest.TestCase):

    def setUp(self):
        """Creem un Excel temporal per a les proves."""
        self.test_file = "test_dataset.xlsx"
        df = pd.DataFrame({
            'A': [1, 2, 3],
            'B': [4, 5, 6]
        })
        df.to_excel(self.test_file, index=False)
    

    def tearDown(self):
        """Eliminem l'Excel temporal després de les proves."""
        if os.path.exists(self.test_file):
            os.remove(self.test_file)
    

    def test_load_dataset_valid(self):
        """Prova de càrrega de dataset des d'un fitxer Excel."""
        df = loading.load_dataset(self.test_file)
        self.assertFalse(df.empty)
        self.assertIn('A', df.columns)
    

    def test_load_dataset_invalid(self):
        """Prova de càrrega de dataset des d'un fitxer no existent."""
        df = loading.load_dataset("non_existent_file.xlsx")
        self.assertTrue(df.empty)


if __name__ == '__main__':
    unittest.main()