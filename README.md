# Retail Business Analytics Project

## Deliverables
- `Business_Analytics_Project.ipynb` — complete ETL, cleaning, feature engineering, KPI analysis, six visualizations, customer segmentation, forecast evaluation and export.
- `dashboard_app.py` — interactive Streamlit dashboard with country/date filters, KPI cards, charts and CSV export.
- `Business_Analytics_Report.pdf` — 3-page report brief with source, methods, limitations and recommendation framework.
- `requirements.txt` — Python dependencies.
- `data/` — place the original UCI workbook here if direct download is unavailable.
- `outputs/` — generated automatically by the notebook.

## Dataset
UCI Machine Learning Repository, **Online Retail** (541,909 rows; UK online retailer; 1 Dec 2010–9 Dec 2011). License: CC BY 4.0.
Dataset page: https://archive.ics.uci.edu/dataset/352/online+retail
Citation: Chen, D. (2015). Online Retail [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5BW33

## Run in Google Colab (recommended)
1. Upload `Business_Analytics_Project.ipynb` to Google Colab.
2. Run all cells. If UCI download fails, download `Online Retail.xlsx` from the UCI page and upload it to the notebook's `data/` folder.
3. Download the generated `outputs/` folder.
4. For the dashboard, in a terminal run:
   `pip install -r requirements.txt`
   `streamlit run dashboard_app.py`

## Important analytical limitations
- Dataset is historical (2010–2011), not current trading data.
- No product cost field exists, so true profit/margin cannot be calculated. Any 20% margin proxy in the notebook is illustrative only.
- Customer lifetime value is represented as observed-period historical revenue, not a predicted lifetime value.
- Forecast is evaluated on a chronological holdout and must be compared with the naïve baseline before use.
