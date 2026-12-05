# Lab 07 · Making a Model Useable — Used Car Price Estimator

**Name:** Jawahir Ali  |  **Roll No:** 2024-SE-34  |  **Course:** CS-3105 Machine Learning
**Live URL:** `<paste your Render URL here>`  ·  **API docs:** `<your URL>/docs`

A saved Lab 06 multiple-linear-regression model (6 popular Pakistani cars) served by FastAPI,
with a small HTML/CSS/JS form on top. One service, one URL.

## Model (from Lab 06)
- Data: `data/pakistan_used_cars_clean.csv` (OLX Pakistan), same filters as Lab 06 Task 4
- Features: `Age` (= 2019 − Year), `KM_k`, `CNG`, one-hot `Model` (Alto = baseline)
- Algorithm: `LinearRegression` inside one scikit-learn `Pipeline`, saved with **joblib**
- Test results (80/20, `random_state=42`): **MAE 1.243 lakh · RMSE 1.831 · R² 0.897**
  (identical to the Lab 06 notebook)

## Structure
```
train_and_save.py      rebuilds the Lab 06 model, saves saved-model/*
saved-model/           model.joblib, metadata.json, metrics.json, input_schema.json
api/                   main.py (routes) · schemas.py (validation) · service.py (model + prediction)
ui/                    index.html · styles.css · app.js
tests/test_api.py      good and bad request checks
requirements.txt       pinned versions (scikit-learn must match the version that saved the model)
render.yaml            deployment config
```

## API
| Route | Purpose |
|---|---|
| `GET /options` | models, fuel types and valid ranges for the form |
| `GET /health` | API up and model loaded? |
| `POST /predict` | `{"model":"Civic","year":2016,"km":60000,"fuel":"Petrol"}` → price in lakh and PKR, a ± MAE range, and a warning if inputs are outside the training range |

## Run locally
```bash
python -m venv venv && source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python train_and_save.py        # optional: regenerates saved-model/
uvicorn api.main:app --reload   # open http://127.0.0.1:8000  (docs at /docs)
pip install pytest httpx && pytest
```

## Limits
Trained on 2005–2018 Cash ads for six models, so other cars or years get a warning. The model
assumes one common depreciation slope for every car, and ignores condition, variant and city.
