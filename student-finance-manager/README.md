# Student Finance Manager (Starter)

This is a starter template for the **Student Finance Manager** project.
It includes a minimal Flask backend and a simple React frontend (structure).

## What is included
- Flask backend with:
  - simple SQLite DB
  - rule-based categorizer (placeholder)
  - naive predictor (placeholder)
- React frontend with a dashboard using Recharts
- Instructions to run locally

## Run backend
```bash
cd backend
python3 -m venv venv
source venv/bin/activate   # on Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

## Run frontend
```bash
cd frontend
npm install
npm start
```

## Next steps (suggestions)
- Improve categorizer using sklearn / spaCy and a small labeled dataset.
- Build a proper predictor using time-series (ARIMA) or ML regression on aggregated monthly data.
- Add authentication, user accounts and per-user data isolation.
- Add budget alerts and goal tracking routes + UI.
