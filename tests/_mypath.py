# -*- coding: utf-8 -*-
import os
import sys


# Directori del fitxer actual
thisdir = os.path.dirname(os.path.abspath(__file__))

# Localitzem la llibreria
libdir = os.path.join(thisdir, '..')

if libdir not in sys.path:
    sys.path.insert(0, libdir)