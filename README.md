# PAC 4: Anàlisi del Rendiment Acadèmic i Abandonament

Paquet de programari per a l'anàlisi de dades universitàries (ETL,
visualització i estadística).

## Estructura del Projecte

- **`src/`**: Codi font (`main.py` i carpeta `modules/`).
  - `modules/`:
    - `ex1_loading.py`: Gestió d'E/S i exploració de dades (Exercici 1).
    - `ex2_cleaning.py`: Gestió de neteja de dades (Exercici 2).
    - `ex3_plotting.py`: Gestió de visualització de dades (Exercici 3).
    - `ex4_analysis.py`: Gestió d'anàlisi de dades (Exercici 4).
- **`data/`**: Conté els fitxers Excel d'entrada.
- **`tests/`**: Tests unitaris.
- **`doc/`**: Documentació HTML generada.
- **`screenshots/`**: captures d'evidència.

## Input Format

El programa requereix que els següents fitxers d'entrada estiguin ubicats a la carpeta `data/`:

1.  `rendiment_estudiants.xlsx`
2.  `taxa_abandonament.xlsx`

El format esperat és Excel (`.xlsx`) amb les estructures de columnes originals proporcionades a l'enunciat de la PAC.

## Steps to Run the Program

Seguiu aquests passos per instal·lar i executar el projecte en un entorn net.

### 1. Instal·lació de dependències

Des de l'arrel del projecte, executeu:

```
pip install -r requirements.txt
```

### 2. Execució

Per executar tot el flux de treball (processament, gràfics i informe) utilitzeu
la comanda general:

```
python src/main.py
```

Opcionalment, podeu executar exercicis específics:

- Només gràfics: python src/main.py -ex 3
- Ajuda i opcions: python src/main.py --help

## Program Output

El programa generarà automàticament els següents fitxers de sortida:

1. Gràfic d'evolució (.png):

   - Ubicació: src/img/evolucio_AlvaradoGraveranAyany.png
   - Descripció: Dos subplots mostrant l'evolució temporal de l'abandonament
     i el rendiment per branques.

2. Informe estadístic (.json):
   - Ubicació: src/report/analisi_estadistic.json
   - Descripció: Fitxer JSON amb metadatos, estadístiques globals, anàlisi per
     branca (tendes) i rànquings.

## Testing & Coverage

Per validar el funcionament del codi i comprovar la cobertura:

Executar tests:

```
coverage run -m unittest discover tests
```

Veure informe de cobertura:

```
coverage report -m
```

## Documentació

La documentació tècnica detallada del codi (docstrings) es troba disponible
en format HTML a la carpeta doc/.

Autor: Ayany Alvarado Graveran
Data: Gener 2026
Llicència: MIT License
