# Parte 1 — Entorno y carga de datos

## Objetivo

Dejar el proyecto funcionando en tu computadora, descargar el Excel oficial sin subirlo a Git, y crear un notebook que lea **una** hoja y muestre cuántas filas y columnas tiene, cómo se llaman y de qué tipo es cada una.

En esta parte no se limpia, no se calculan importes y no se grafica. Eso empieza en la parte 2.

## Qué vas a aprender

La documentación de pandas, Jupyter, pip, Ruff y pytest está en inglés. La de Python y la de Git, y las páginas de GitHub enlazadas aquí, están en español.

**Python.** El entorno virtual aísla las librerías de este proyecto. [`venv`](https://docs.python.org/es/3/library/venv.html) es la herramienta de la biblioteca estándar. El [tutorial](https://docs.python.org/es/3/tutorial/index.html) cubre el lenguaje si necesitas repasar. [`pathlib`](https://docs.python.org/es/3/library/pathlib.html) construye rutas de archivo sin atarlas a un solo sistema operativo: te va a servir porque el notebook y el Excel no viven en la misma carpeta.

**pip.** La [guía de pip](https://pip.pypa.io/en/stable/user_guide/) explica cómo instalar lo que lista `requirements.txt`.

**pandas.** Empieza por [Getting started](https://pandas.pydata.org/docs/getting_started/index.html). Para leer el libro de Excel, la sección de [IO tools](https://pandas.pydata.org/docs/user_guide/io.html) y la referencia de [`pandas.read_excel`](https://pandas.pydata.org/docs/reference/api/pandas.read_excel.html). Esa página dice cómo elegir una hoja por su nombre. Después de cargar, [`DataFrame.shape`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.shape.html) y [`DataFrame.dtypes`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.dtypes.html) son las dos comprobaciones de esta parte.

**Jupyter.** [Cómo arrancar](https://docs.jupyter.org/en/stable/start/index.html) y la [guía del notebook](https://jupyter-notebook.readthedocs.io/en/stable/notebook.html): celdas de código, celdas de texto y en qué carpeta queda ejecutando el kernel.

**Ruff y pytest.** [Ruff](https://docs.astral.sh/ruff/) revisa y formatea módulos Python. [pytest](https://docs.pytest.org/en/stable/getting-started.html) corre `tests/`. En esta parte el test que ya existe solo comprueba que las carpetas del esqueleto siguen ahí. No estás escribiendo tests del análisis.

**Git y GitHub.** En el [libro de Git en español](https://git-scm.com/book/es/v2): [obtener un repositorio](https://git-scm.com/book/es/v2/Fundamentos-de-Git-Obteniendo-un-repositorio-Git), [guardar cambios](https://git-scm.com/book/es/v2/Fundamentos-de-Git-Guardando-cambios-en-el-Repositorio), [trabajar con remotos](https://git-scm.com/book/es/v2/Fundamentos-de-Git-Trabajar-con-Remotos) y [qué es una rama](https://git-scm.com/book/es/v2/Ramificaciones-en-Git-%C2%BFQu%C3%A9-es-una-rama%3F). En GitHub: [GitHub flow](https://docs.github.com/es/get-started/using-github/github-flow), [crear un pull request](https://docs.github.com/es/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request) y [qué es una revisión](https://docs.github.com/es/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/about-pull-request-reviews).

**Licencia de los datos.** El resumen en español de CC BY 4.0 está en el [resumen legal](https://creativecommons.org/licenses/by/4.0/deed.es). Hay que citar al autor. La cita y el enlace de descarga están en [`data/README.md`](../../data/README.md).

## Tareas

1. Instala Python 3.12, la misma serie que fija `.python-version`. La página de descargas es <https://www.python.org/downloads/>. Clona este repositorio.
2. Crea un entorno virtual dentro del repo, actívalo e instala `requirements.txt`. Los comandos están más abajo; salen de la documentación de `venv` y de pip.
3. Ejecuta Ruff (lint y formato) y pytest. El repositorio está casi vacío: el objetivo es ver que las herramientas responden, no que el análisis ya exista.
4. Lee [`data/README.md`](../../data/README.md) y la [página del dataset](https://archive.ics.uci.edu/dataset/502/online+retail+ii). En una celda de texto del notebook, escribe con tus palabras la fuente, la licencia y la cita. Deja claro que `Customer ID` es un identificador numérico anonimizado: no se enriquece ni se usa para identificar a una persona.
5. Descarga el zip oficial y extrae `online_retail_II.xlsx` en `data/raw/`, con ese nombre. La fuente de esta parte es ese Excel de UCI. El libro pesa unos 44 MB y se queda fuera de Git.
6. Comprueba el ignore. `git check-ignore -v data/raw/online_retail_II.xlsx` tiene que mostrar una regla de `.gitignore`. La documentación del comando está en <https://git-scm.com/docs/git-check-ignore>. Si el archivo aparece en `git status` como pendiente de commit, no lo agregues.
7. Crea el notebook `notebooks/01_entorno_y_carga.ipynb`. Jupyter suele usar como carpeta de trabajo la carpeta del notebook, y el Excel está en `data/raw/` desde la raíz del repo. La ruta que le pases a pandas tiene que encontrar ese archivo desde donde esté corriendo el kernel. `pathlib` es la herramienta de la biblioteca estándar para armar esa ruta. Confirma que el archivo se encuentra antes de interpretar la tabla.
8. Abre el libro y anota los nombres de las hojas. Tienen que ser `Year 2009-2010` y `Year 2010-2011`. Si el archivo que descargaste trae otros nombres, detente y descríbelo en el PR: sigue siendo el archivo oficial, y el diccionario del repo hay que corregirlo.
9. Carga **una** hoja en un DataFrame. Entre las dos hojas, UCI reporta 1 067 371 filas, y leer Excel puede tardar y usar bastante memoria. La segunda hoja puede esperar a que la primera abra bien.
10. Muestra el número de filas, el número de columnas, los nombres de las columnas y el tipo de cada una. Esos datos son la evidencia de esta parte. El resumen basta: una fila suelta puede incluir `Customer ID`, y ese identificador no va en el notebook ni en el PR.
11. En una celda de texto, explica con tus palabras qué representa una fila, en qué moneda está el precio, y en qué se diferencia el encabezado real de los nombres de la página de UCI (`InvoiceNo`, `UnitPrice`, `CustomerID`). El diccionario de [`data/README.md`](../../data/README.md) es la referencia; la comprobación la haces tú al cargar.
12. Ahí termina la parte. El resultado es la hoja cargada y descrita. Limpiar, rellenar vacíos, filtrar cancelaciones, calcular importes y graficar corresponde a las partes 2 a 7. Contar nulos es la parte 2.
13. Guarda el notebook. El commit incluye el notebook (y cualquier `.py` que hayas necesitado). No incluye el Excel ni un export de la tabla.

## Comandos de entorno

Son los de la documentación de Python, pip, Ruff, pytest y Jupyter, no una solución del análisis. En Linux o macOS, desde la raíz del repo:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
ruff check .
ruff format --check .
pytest
jupyter lab
```

En Windows, el entorno se crea con `py -3.12 -m venv .venv` y se activa con `.venv\Scripts\activate`. El resto no cambia. `.venv/` está en `.gitignore`.

## Definition of Done

- [ ] Hay un entorno virtual con Python 3.12 y las dependencias de `requirements.txt` instaladas.
- [ ] `ruff check .`, `ruff format --check .` y `pytest` pasan en local.
- [ ] `data/raw/online_retail_II.xlsx` está en tu máquina y `git check-ignore` lo señala como ignorado.
- [ ] `notebooks/01_entorno_y_carga.ipynb` carga una hoja y muestra filas, columnas, nombres y tipos.
- [ ] Hay una nota tuya: qué es una fila, la moneda, y la diferencia entre el encabezado del archivo y los nombres de UCI.
- [ ] El pull request usa la plantilla, trae evidencia y el diff no contiene el Excel ni filas con `Customer ID`.
- [ ] No agregaste datos externos al identificador de cliente.

## Cómo abrir el pull request

Trabaja en este repositorio, en una rama nueva. El flujo está descrito en [CONTRIBUTING.md](../../CONTRIBUTING.md) y en la documentación de GitHub enlazada arriba.

Desde `main` actualizado:

```bash
git checkout main
git pull
git checkout -b part-01-entorno-y-carga
git status
git check-ignore -v data/raw/online_retail_II.xlsx
git add notebooks/01_entorno_y_carga.ipynb
git commit -m "Load one sheet of the retail workbook in a notebook."
git push -u origin HEAD
```

`git status`, antes de `git add`, es el momento de confirmar que el Excel no está en la lista. Agrega solo lo que quieres versionar. Si creaste algún `.py`, inclúyelo en el `git add`. No uses `git add -f` ni `git add data/`.

En GitHub, abre el pull request contra `main`. Si la plantilla [`.github/pull_request_template.md`](../../.github/pull_request_template.md) ya está en `main`, GitHub rellena la descripción. Completa **Evidencia de que funciona** con la salida de Ruff, pytest y el resumen de la tabla (forma, columnas, tipos). Sin filas de clientes.

Cada push vuelve a correr el workflow de CI. Tiene que quedar en verde. El revisor comenta con observaciones y enlaces a la documentación. No te va a devolver el notebook corregido. Cuando la definición de terminado se cumple y la revisión te convence, combinas tú el pull request.
