
# Data Science Project Scaffold

**What's included**
- Notebooks (as Python scripts) for each required section:
  - 01_data_collection_and_wrangling.py
  - 02_eda_visualizations.py
  - 03_sql_analysis.py
  - 04_folium_map.py
  - 05_dash_dashboard.py
  - 06_predictive_classification.py
- `presentation.pdf` – a basic slide deck with required slides
- `requirements.txt` – list of Python packages used
- `data/` – placeholder folder where you should put your dataset (or scripts will download if URL provided)

**How to use**
1. Create a virtual environment: `python -m venv venv && source venv/bin/activate` (Windows: `venv\\Scripts\\activate`)
2. Install requirements: `pip install -r requirements.txt`
3. Put your dataset in the `data/` folder or update the download URL in `01_data_collection_and_wrangling.py`
4. Run the scripts or convert the `.py` to notebooks using `jupytext` if preferred.
