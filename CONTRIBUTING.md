# How this project is reviewed

English summary: the author writes every part of the analysis on its own branch and opens one pull request per part. The reviewer comments like a pull-request review (feedback and links to official docs) and does not paste corrected code. The author merges when the definition of done is met and the review is addressed.

El resto de esta página está en español, que es el idioma de trabajo.

## De qué se trata

Este repositorio es un proyecto de aprendizaje y de portafolio. Tú escribes el análisis. Quien revisa no lo escribe por ti. La guía de estudio está en [`docs/guide/`](docs/guide/README.md). Solo la parte 1 está desarrollada; las demás son un título hasta que llegue su turno.

## Ciclo de cada parte

1. Lee la parte en `docs/guide/`. Si todavía no tiene guía larga, el título del índice dice qué resultado se espera, y lo concretas tú en el PR.
2. Actualiza `main` y crea una rama en este mismo repositorio. No hace falta un fork. Un nombre claro basta, por ejemplo `part-01-entorno-y-carga`.
3. Trabaja solo esa parte. No adelantes la limpieza, los KPI ni los gráficos en el PR de la carga.
4. Antes de publicar, corre en local `ruff check .`, `ruff format --check .` y `pytest`.
5. Abre un pull request hacia `main`. Una parte, un PR. Completa la plantilla, sobre todo **Evidencia de que funciona**.
6. El revisor lee el diff y comenta: qué no se entiende, qué riesgo ve y qué página de la documentación oficial lo cubre. No pega el notebook corregido ni la función reescrita.
7. Tú respondes, ajustas lo que te convenza y pides otra mirada si todavía hay dudas.
8. Cuando la definición de terminado se cumple y la revisión te deja conforme, combinas el PR en `main` (el botón *Merge pull request*).

El detalle de la parte 1, incluidos los comandos de Git, está en [`docs/guide/01-entorno-y-carga.md`](docs/guide/01-entorno-y-carga.md).

## Qué se espera del revisor

- Mira el diff, la evidencia y el checklist. No reescribe la solución.
- Si algo falla, lo dice en palabras y señala la documentación (pandas, matplotlib, Python, Jupyter, Git, GitHub).
- Puede preguntar "qué intentabas medir aquí" o "esta cifra no cuadra con el periodo". No responde con el código que él habría escrito.
- No pide que se suba el Excel ni un extracto fila a fila con `Customer ID`.

## Qué se espera de ti

- El código y el texto de los notebooks son tuyos.
- Puedes preguntar por un concepto o por qué una página de la documentación no te cierra. Pedir "escríbeme la función" se sale de este acuerdo.
- Cada push vuelve a lanzar el workflow de CI. El PR se combina con CI en verde.
- La plantilla está en [`.github/pull_request_template.md`](.github/pull_request_template.md). GitHub la carga sola cuando ese archivo ya está en `main`.

## Qué no entra en Git

- `data/raw/online_retail_II.xlsx` ni otra copia del dataset. `.gitignore` cubre `data/raw/`, `data/processed/`, `*.xlsx` y `*.xls`. Compruébalo con `git check-ignore` antes de hacer commit. No uses `git add -f` con esos archivos.
- Extractos fila a fila que lleven `Customer ID`. Ese campo es un código numérico anonimizado. No se enriquece ni se intenta identificar a una persona.
- Secretos, `.env` o el entorno virtual (`.venv/` ya está ignorado).

Documentación de Git sobre ignore: <https://git-scm.com/docs/gitignore> y <https://git-scm.com/docs/git-check-ignore>.
