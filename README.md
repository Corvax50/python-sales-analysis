# Sales analysis in Python

Portfolio project by Corvax, for data analyst and data scientist roles. The work is a commercial analysis of public retail transactions in Python: load a raw extract, inspect and clean it, define features and KPIs, study change over time, compare customers and products, and write findings that the calculations support.

The author writes that analysis, one part at a time. The notebooks and `src/` start empty so the work can land in later pull requests. This repository is the scaffold: folders, tools, and a study guide.

## Dataset

**Online Retail II**, UCI Machine Learning Repository, donated by Daqing Chen.

| | |
| --- | --- |
| Page | <https://archive.ics.uci.edu/dataset/502/online+retail+ii> |
| DOI | <https://doi.org/10.24432/C5CG6D> |
| File | `online_retail_II.xlsx` (about 44 MB), not stored in this repository |
| Sheets | `Year 2009-2010`, `Year 2010-2011` |
| Period | 1 December 2009 to 9 December 2011, as described by UCI |
| Scale | 1,067,371 instances reported by UCI |
| Contents | Invoice lines from a UK-based, non-store online retailer of all-occasion giftware. Many customers are wholesalers. |

**License:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/legalcode).

**Attribution:** Chen, D. (2012). Online Retail II [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D.

Download steps and the column dictionary are in [data/README.md](data/README.md).

`Customer ID` is a numeric code assigned in the dataset, not a person's name. It is an anonymized identifier. Do not enrich it, do not join it to other data to re-identify someone, and do not commit row-level extracts that include it.

## Setup

Python **3.12**, pinned in [`.python-version`](.python-version). Direct dependencies are pinned in [`requirements.txt`](requirements.txt):

- [pandas](https://pandas.pydata.org/docs/getting_started/index.html)
- [matplotlib](https://matplotlib.org/stable/users/index.html)
- [Jupyter](https://docs.jupyter.org/en/stable/start/index.html)
- [openpyxl](https://openpyxl.readthedocs.io/en/stable/), which pandas uses to read `.xlsx`
- [Ruff](https://docs.astral.sh/ruff/) for lint and format
- [pytest](https://docs.pytest.org/en/stable/getting-started.html)

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

On Windows, from the repository root:

```bat
py -3.12 -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Check the tools, then start Jupyter from the repository root:

```bash
ruff check .
ruff format --check .
pytest
jupyter lab
```

Ruff covers Python modules. Notebooks and Markdown are excluded in [`ruff.toml`](ruff.toml). GitHub Actions runs the same Ruff and pytest commands on every pull request ([`.github/workflows/ci.yml`](.github/workflows/ci.yml), [Actions quickstart](https://docs.github.com/en/actions/get-started/quickstart)).

The workbook is a manual download into `data/raw/`. It is gitignored. See [data/README.md](data/README.md).

## Repository layout

```text
.
├── .github/
│   ├── pull_request_template.md
│   └── workflows/ci.yml
├── data/
│   ├── README.md
│   ├── raw/                 # local workbook, gitignored
│   └── processed/           # derived tables, gitignored
├── docs/guide/              # study guide, in Spanish
├── notebooks/               # analysis notebooks, written by the author
├── reports/figures/         # charts worth keeping
├── src/sales_analysis/      # empty package, for code extracted later
├── tests/                   # scaffold check; analysis tests come later
├── CONTRIBUTING.md
├── requirements.txt
├── ruff.toml
└── .python-version
```

## Workflow

One part, one branch, one pull request, into `main`.

The author writes the code. The reviewer reads the diff and answers as a pull-request review: what is unclear, what is risky, and which official documentation covers it. The reviewer does not paste corrected code. The author merges when the definition of done is met and the review is addressed.

The working agreement is in [CONTRIBUTING.md](CONTRIBUTING.md) (Spanish). The study guide is in [docs/guide/](docs/guide/README.md) (Spanish). Only part 1 is written in full. Parts 2–8 are one line each in the guide index.

## Progress

- [ ] **Part 1 — Environment and data loading** ([guide](docs/guide/01-entorno-y-carga.md))
  - [ ] Python 3.12 virtual environment and `requirements.txt` installed
  - [ ] `ruff check .`, `ruff format --check .`, and `pytest` pass locally
  - [ ] `online_retail_II.xlsx` downloaded into `data/raw/` and left untracked
  - [ ] A notebook loads one sheet and shows the shape, column names, and dtypes
  - [ ] A short note, in the author's words, of what one row represents
  - [ ] Pull request open, with evidence, and no raw data in the diff
- [ ] **Part 2 — Inspection and cleaning**
- [ ] **Part 3 — Feature creation**
- [ ] **Part 4 — Aggregations and KPIs**
- [ ] **Part 5 — Time trends**
- [ ] **Part 6 — Customer and product analysis**
- [ ] **Part 7 — Visualization**
- [ ] **Part 8 — Findings written in Key findings**

## Key findings

> **Placeholder.** This section is empty on purpose.
> After part 8, replace this note with findings from the analysis: each figure, the period it covers, and the comparison that supports the sentence.
> Leave this placeholder in place until that work exists.

<!-- KEY_FINDINGS -->

## License

The repository code is licensed under the Apache License 2.0. The `LICENSE` and `NOTICE` files are added in the pull request that follows this one. The Online Retail II dataset remains under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode); the citation is in the Dataset section.
