# Zippto Night Intelligence
An evidence-first analytics project for the Zippto Night Owl challenge.

## What this project does
- Loads the supplied CSV/JSON files.
- Profiles data and flags duplicate, missing, and timestamp issues.
- Creates a reproducible cleaned dataset.
- Calculates the 12 assignment metrics where source columns are available.
- Provides an interactive Streamlit dashboard.
- Exports result tables for a one-page CFO memo.

## Setup
1. Extract the challenge ZIP into `data/raw/` (keep the original filenames).
2. Install Python 3.10+.
3. Run `pip install -r requirements.txt`.
4. Run `python src/analyze.py`.
5. Run `streamlit run app.py`.

The analysis deliberately does not invent missing fields or business results. It writes a schema report when column names need mapping.
