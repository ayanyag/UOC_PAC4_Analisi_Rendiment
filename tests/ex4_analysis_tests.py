# -*- coding: utf-8 -*-
"""
Tests per al mòdul d'Anàlisi (Exercici 4).
Verifica la generació de l'informe JSON i els càlculs estadístics.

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

import json
import unittest
import pandas as pd
from src.modules import ex4_analysis as analysis


class TestEx4Analysis(unittest.TestCase):
    def setUp(self):
        # Dades mock per a l'anàlisi
        self.df_clean = pd.DataFrame({
            'Curs Acadèmic': ['19-20', '20-21', '19-20', '20-21'],
            'Branca': ['Ciències', 'Ciències', 'Enginyeria', 'Enginyeria'],
            'Taxa rendiment': [0.8, 0.9, 0.6, 0.5],          
            '% Abandonament a primer curs': [0.1, 0.05, 0.2, 0.25]
        })
        
        # Definim el fitxer que esperem
        self.output_file = "src/report/analisi_estadistic.json"


    def tearDown(self):
        """
        Neteja: S'executa SEMPRE al final.
        Assegura que no deixem fitxers brossa.
        """
        if os.path.exists(self.output_file):
            os.remove(self.output_file)


    def test_analysis(self):
        # Assegurem que el fitxer no existeix abans de la prova
        if os.path.exists(self.output_file):
            os.remove(self.output_file)

        # Cridem la funció d'anàlisi
        analysis.analyze_dataset(self.df_clean)

        # Comprovem que el fitxer s'ha creat
        self.assertTrue(
            os.path.exists(self.output_file),
            f"No s'ha trobat el fitxer JSON a {self.output_file}."
        )

        # Verifiquem el contingut de l'informe
        with open(self.output_file, 'r', encoding='utf-8') as f:
            report = json.load(f)

        # Verifiquem que les claus esperades estan presents
        expected_keys = [
            'metadata', 
            'estadisticas_globales', 
            'analisis_por_rama', 
            'ranking_ramas'
        ]
        for key in expected_keys:
            self.assertIn(
                key, report, f"Falta la clau '{key}' al JSON generat."
            )

        # Comprovem que 'Ciències' apareix a l'anàlisi per branca
        self.assertIn('Ciències', report['analisis_por_rama'])

        # Verifiquem que el rànquing està ordenat correctament
        best_perf = report['ranking_ramas']['mejor_rendimiento'][0]
        self.assertEqual(
            best_perf, 'Ciències',
            f"La branca amb millor rendiment hauria de ser 'Ciències', però és {best_perf}."
        )


if __name__ == '__main__':
    unittest.main()