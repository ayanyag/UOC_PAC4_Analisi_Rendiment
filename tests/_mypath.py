# -*- coding: utf-8 -*-
"""
Mòdul de configuració de rutes (Pathing).
Permet que els tests trobin el codi font a la carpeta 'src'
sense necessitat d'instal·lar el paquet al sistema.

Assignatura: Programació per a la Ciència de Dades - PAC4
Autor: Ayany Alvarado Graveran
Data: Gener 2026
"""

import os
import sys


# Directori del fitxer actual
thisdir = os.path.dirname(os.path.abspath(__file__))

# Localitzem la llibreria
libdir = os.path.join(thisdir, '..')

if libdir not in sys.path:
    sys.path.insert(0, libdir)
