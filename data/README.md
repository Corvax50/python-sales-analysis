# Data

The analysis uses **Online Retail II** from the UCI Machine Learning Repository. The workbook is not in git. Download it yourself and keep it on your machine.

## Source

- Dataset page: <https://archive.ics.uci.edu/dataset/502/online+retail+ii>
- DOI: <https://doi.org/10.24432/C5CG6D>
- Direct zip (the archive contains `online_retail_II.xlsx`): <https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip>
- Creator: Daqing Chen
- License: [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/legalcode)

Citation, required by the license:

> Chen, D. (2012). Online Retail II [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D.

UCI describes every transaction of a UK-based, registered, non-store online retailer from 1 December 2009 to 9 December 2011. The company sells all-occasion giftware, and many of its customers are wholesalers. UCI reports 1,067,371 instances and marks the dataset as having missing values.

## How to download

1. Open the dataset page, or the direct zip link above.
2. Download the zip and extract `online_retail_II.xlsx` (about 44 MB).
3. Place that file at `data/raw/online_retail_II.xlsx`. Leave the name as it is.
4. Confirm that Git will not commit it:

```bash
git check-ignore -v data/raw/online_retail_II.xlsx
```

The command should print a rule from `.gitignore`. Do not force-add this file (`git add -f`). Files under `data/processed/` are gitignored the same way. Spreadsheets (`*.xlsx`, `*.xls`) are ignored anywhere in the tree.

`pandas` reads `.xlsx` through [openpyxl](https://openpyxl.readthedocs.io/en/stable/), which is already listed in `requirements.txt`. The study guide for the load is [part 1](../docs/guide/01-entorno-y-carga.md) (Spanish).

## Identifiers

`Customer ID` is a numeric code, not a name. Treat it as an anonymized identifier. Do not enrich it from other datasets, do not try to re-identify a person, and do not commit row-level extracts that contain it.

## Sheets and columns

The workbook has two sheets: `Year 2009-2010` and `Year 2010-2011`.

UCI's prose uses slightly different names from the header in the file. Trust the header of the file you downloaded.

| Column in the file | Name in the UCI description | Meaning |
| --- | --- | --- |
| `Invoice` | InvoiceNo | Invoice code. A value that starts with `C` is a cancellation. |
| `StockCode` | StockCode | Product code. |
| `Description` | Description | Product name. |
| `Quantity` | Quantity | Units of that product on the invoice line. |
| `InvoiceDate` | InvoiceDate | Date and time of the invoice. |
| `Price` | UnitPrice | Unit price in pounds sterling (GBP). |
| `Customer ID` | CustomerID | Numeric customer code. See Identifiers above. |
| `Country` | Country | Country name. |

Part 1 is loading one sheet and recording its shape. Cleaning comes later. The full workbook is about a million rows, and Excel is heavy to read, so start with a single sheet.
