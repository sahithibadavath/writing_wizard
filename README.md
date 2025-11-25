# Writing Wizard — Mini Content-Insight Web App

This small project demonstrates a Flask web app that accepts a text paragraph, runs a basic ML model (sentiment), calculates word count, extracts simple keywords, stores results in a MySQL table, and shows results on a results page.

Quick steps

1. Create and activate a Python virtual environment.
2. Install requirements: `pip install -r requirements.txt`.
3. Configure MySQL and run `db/setup.sql` to create the `submissions` table.
4. (Optional) Train the model: `python train_model.py` — this creates `model/sentiment_pipeline.joblib`.
5. Run the app: `python app.py` and open `http://127.0.0.1:5000/`.

Environment variables (defaults shown):
- `DB_HOST` (default: `localhost`)
- `DB_USER` (default: `root`)
- `DB_PASSWORD` (default: ``)
- `DB_NAME` (default: `writing_wizard`)

Files of interest

- `app.py` — Flask backend and routes.
- `train_model.py` — trains a small sentiment pipeline and saves it (joblib).
- `db/setup.sql` — SQL to create the `submissions` table.
- `scripts/read_results.py` — utility to read stored results from the DB.
- `templates/index.html`, `templates/results.html` — frontend pages.

Notes

- The training script uses a small built-in sample dataset; for production, replace with a larger labeled dataset.
- The sentiment prediction is binary (positive/negative); the app will label low-confidence predictions as `Neutral`.
