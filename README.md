# DSA 1080A – Future Data Lab
## Project 09: E-commerce of the Future – Sustainable Shopping

A beginner-level, reproducible descriptive data investigation using **Python, Pandas and Matplotlib**, developed in **VS Code**, documented in Jupyter Notebooks and version-controlled with **GitHub**.

## Dataset
Brazilian E-Commerce Public Dataset by Olist: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
Provider: Olist. Kaggle lists CC BY-NC-SA 4.0. Period: 2016–2018. Currency: BRL. Enter the actual download date in `docs/DATA_SOURCE.md`.

**Important topic limitation:** The Olist dataset does not include verified sustainability labels or an explicit product-return field. Cancelled orders are not product returns. Ask the lecturer to approve an adapted scope or use a different lawful dataset before claiming to investigate sustainability labels or returns.

## Folder structure
```text
Sustainable_Ecommerce_Analysis/
├── data/raw/                 # Original Olist CSVs (not committed)
├── data/processed/           # Cleaned analysis data
├── notebooks/                # Five notebooks, in execution order
├── src/                      # Reusable Pandas data functions
├── visuals/                  # Five Matplotlib PNG charts
├── report/                   # Data dictionary, audits, result tables, report
├── docs/                     # Proposal, source notes, weekly checklist
├── run_analysis.py           # Reproducible cleaning + chart pipeline
├── requirements.txt
├── GITHUB_SETUP.md
└── README.md
```

## Setup in VS Code (Windows)
1. Download the Kaggle dataset ZIP and extract all CSVs into `data/raw/`.
2. Open this project folder in VS Code.
3. Open Terminal → New Terminal.
4. Create a virtual environment:
   `py -m venv .venv`
5. Activate PowerShell:
   `.venv\Scripts\Activate.ps1`
   (Command Prompt: `.venv\Scripts\activate.bat`)
6. Install packages:
   `python -m pip install -r requirements.txt`
7. Open each notebook and select the `.venv` Python kernel.
8. Run notebooks in numerical order from `00` to `04`.

## Notebook order
- `00_beginner_python.ipynb` – beginner Python concepts and dataset proof.
- `01_problem_and_data_acquisition.ipynb` – objectives, source, initial dataset validation.
- `02_exploration_and_quality_audit.ipynb` – profiling, data dictionary and quality checks.
- `03_cleaning_and_analysis.ipynb` – cleaning log and five research questions.
- `04_visualization.ipynb` – five Matplotlib chart types and findings summary.

## Run the automated pipeline
After placing the CSVs in `data/raw/` and installing requirements:

```bash
python run_analysis.py
```

This saves a cleaned dataset, quality/analysis result tables and five PNG charts. It stops if the cleaned data does not meet 15,000 rows and 10 columns. Never repeat rows to meet the requirement.

## GitHub
Follow `GITHUB_SETUP.md`. Each of the four members must contribute meaningful commits. Do not upload raw dataset files unless allowed by the dataset licence and your lecturer.
