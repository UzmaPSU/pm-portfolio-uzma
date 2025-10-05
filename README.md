# AI Use-Case Prioritizer

Rank candidate AI automation ideas by **Impact × Confidence ÷ Effort** with optional cost savings.

## Quickstart
```bash
pip install -r requirements.txt
streamlit run app/streamlit_app.py
```

## Data Schema (CSV)
- `use_case`, `business_unit`, `manual_hours_per_month`, `volume`, `error_rate`, `risk`, `confidence`, `dev_weeks`, `annual_savings_usd`

## Output
- Ranked list with ROI and RICE
- Downloadable CSV + PNG chart (TBD)
