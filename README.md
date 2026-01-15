# PAC 4: Anàlisi del rendiment dels estudiants universitaris a Catalunya

Aquest projecte implementa un pipeline per analitzar la relació entre el rendiment acadèmic i les taxes d'abandonament al Sistema Universitari a Catalunya.

El sistema està dissenyat com un paquet de Python modular que permet:

1.  **Ingesta de dades:** Càrrega de fitxers Excel.
2.  **Neteja de dades:** Homogeneïtzació i fusió de datasets heterogenis.
3.  **Visualització:** Generació de gràfics d'evolució temporal per branca de coneixement.
4.  **Anàlisi estatística:** Càlcul de correlacions (Pearson), regressions lineals per detectar tendències i generació d'informes en format JSON.

Aquest programari ha estat desenvolupat com a part de l'assignatura _Programació per a la Ciència de Dades_ de la UOC.

## Estructura del Projecte

El projecte segueix una arquitectura modular per separar responsabilitats:

```text
Programacio_Dades_PAC4/
├── data/                  # Datasets d'entrada (.xlsx)
├── doc/                   # Documentació generada automàticament (HTML)
├── examples/              # Informe JSON proporcionat com a exemple
├── screenshots/           # Evidències d'execució (Tests, Linting, Docs)
├── src/
│   ├── img/               # Gràfics (.png)
│   ├── modules/           # Codi font modular
│   │   ├── ex1_loading.py
│   │   ├── ex2_cleaning.py
│   │   ├── ex3_plotting.py
│   │   └── ex4_analysis.py
│   ├── report/            # Informes (.json)
│   └── main.py            # Punt d'entrada
├── tests/                 # Suite de Tests Unitarios i d'Integració
├── .coverage
├── .gitignore
├── .pylintrc
├── LICENSE                # Llicència d'ús
├── README.md              # Documentació principal
└── requirements.txt       # Dependències del projecte
```

## Input Format

El programa requereix que els següents fitxers d'entrada estiguin ubicats a la carpeta `data/`:

1.  `rendiment_estudiants.xlsx`
2.  `taxa_abandonament.xlsx`

El format esperat és Excel (`.xlsx`) amb les estructures de columnes originals proporcionades a l'enunciat de la PAC.

## Instal·lació i Requisits

El projecte requereix Python 3.8+ (Requerit per suport de f-strings i actualitzacions de seguretat). Es recomana utilitzar un entorn virtual (venv/conda).

### 1. Crear l'entorn virtual (opcional però recomanat):

```
# Crear l'entorn
python -m venv venv

# Activar l'entorn
sourse ./venv/bin/activate  # En Linux/Mac
.\venv\Scripts\activate     # En Windows
```

### 2. Instal·lar dependències:

Disposeu de dues opcions per instal·lar el projecte.

Opció A: Instal·lació com a Paquet. Aquesta opció instal·lar el projecte en mode editable i resoldre les dependències automàticament.

```
pip install -e
```

Opció B: Instal·lació Estàndard (Via requirements.txt). Des de l'arrel del projecte, executeu:

```
pip install -r requirements.txt
```

### Guia d'ús

Per executar tot el flux de treball (processament, gràfic i informe) utilitzeu la comanda general:

```
python src/main.py
```

Opcionalment, podeu executar exercicis específics utilitzant el flag `-ex`:

```
python src/main.py -ex 3  # Executa només l'exercici 3
```

Per mostrar les opciones disponibles:

```
python src/main.py --help
```

## Program Output

El programa generarà automàticament els següents fitxers de sortida:

1. Gràfic d'evolució (.png):

   - Ubicació: src/img/
   - Descripció: Dos subplots mostrant l'evolució temporal de l'abandonament i el rendiment per branques.

2. Informe estadístic (.json):
   - Ubicació: src/report/
   - Descripció: Fitxer JSON amb metadatos, estadístiques globals, anàlisi per branca (tendes) i rànquings.

## Testing & Coverage

Per validar el funcionament del codi i comprovar la cobertura:

### Execució de Tests Unitaris:

Per validar el codi s'utilitza la llibreria nativa `unittest`.

```
python tests/test_public.py
```

### Anàlisi de cobertura (coverage)

Per verificar quin percentatge de codi està testejat:

```
coverage run --source=src -m unittest discover -s tests -p "*_tests.py"
coverage report -m --omit="src/main.py"
```

### Linting (Pylint)

Per verificar l'adhesió a l'estàndard PEP 8:

```
pylint src/modules
```

## Documentació

La documentació tècnica detallada del codi (docstrings) es troba disponible en format HTML a la carpeta doc/.

## Decisions de dissny i arquitectura

Durant el desenvolupament s'han pres les següents decisions:

1. Cada exercici s'ha encapsulat en el seu propi mòdul (`loading`, `cleaning`, etc.). Això facilita el mantenimient i permet testejar cada exercici de forma aïllada.
2. S'ha implementat un sistema de detecció de l'arrel del projecte (basat en `pathlib` i `os`) que garanteix que el codi funcioni independentment de des d'on s'executi la terminal.
3. Per als tests de gràfics i anàlisis hem utilitzat dades simulades per assegurar que els tests són deterministes i ràpids.
4. Hem realitzat una anàlisi exploratòria prèvia (s'inclou a la carpeta /src) per validar l'esquema de dades. Aqueste anàlisi ha permès detectar que el dataset d'Abandonament no contenia la columna 'Integrat S/N' requerida. Mitjançant l'anàlisi de valors únics, hem determinat que la columna 'Tipus de centre' n'era l'equivalent semàntic i s'ha procedit al seu mapatge automàtic per garantir la integritat del merge.

## Referències i Bibliografia

Per al desenvolupament d'aquest paquet de programari s'han consultat les següents fonts oficials i documentació tècnica:

- **Python Software Foundation.** (2025). _Python 3.12 Documentation: The Python Standard Library_. Recuperat de [https://docs.python.org/3/](https://docs.python.org/3/)
- **Python Software Foundation.** (2020). _unittest — Unit testing framework_. Recuperat de [https://docs.python.org/3.8/library/unittest.html#unittest.TestCase.debug](https://docs.python.org/3.8/library/unittest.html#unittest.TestCase.debug)
- **Python Packaging Authority (PyPA).** (2025). _Setuptools Documentation_. Recuperat de [https://setuptools.pypa.io/en/latest/setuptools.html](https://setuptools.pypa.io/en/latest/setuptools.html)
- **Waskom, M. et al.** (2024). _Seaborn: Statistical Data Visualization_. Recuperat de [https://seaborn.pydata.org/](https://seaborn.pydata.org/)
- **The pandas development team.** (2024). _pandas documentation_. Recuperat de [https://pandas.pydata.org/docs/](https://pandas.pydata.org/docs/)
- **Software Carpentry.** (n.d.). _Intermediate and Advanced Software Carpentry: Structuring Python Projects_. Recuperat de [https://intermediate-and-advanced-software-carpentry.readthedocs.io/en/latest/structuring-python.html](https://intermediate-and-advanced-software-carpentry.readthedocs.io/en/latest/structuring-python.html)
- **DrivenData.** (n.d.). _Cookiecutter Data Science: A Logical, Reasonably Standardized Project Structure for Doing and Sharing Data Science Work_. Recuperat de [https://cookiecutter-data-science.drivendata.org/](https://cookiecutter-data-science.drivendata.org/)
- **GitHub.** (2025). _Set up Git_. GitHub Docs. Recuperat de [https://docs.github.com/en/get-started/git-basics/set-up-git](https://docs.github.com/en/get-started/git-basics/set-up-git)
- **Open Source Initiative.** (n.d.). _The MIT License_. Recuperat de [https://opensource.org/licenses/MIT](https://opensource.org/licenses/MIT)
- **Python Packaging Authority (PyPA).** (n.d.). Sample Project Module. GitHub Repository. Recuperat de https://github.com/pypa/sampleproject

---

**Autor:** Ayany Alvarado Graveran
**Data:** Gener 2026
**Llicència:** Aquest projecte es distribueix sota la llicència MIT. Vegeu el fitxer `LICENSE` per a més detalls.
