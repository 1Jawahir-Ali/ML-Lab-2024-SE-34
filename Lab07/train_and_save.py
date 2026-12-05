"""Lab 07 - Step 1: rebuild the Lab 06 'full' model as ONE pipeline and save it.

Same data filter, same features, same split (random_state=42) as Lab 06 Task 4-6.
Run:  python train_and_save.py
"""
import json
from datetime import date
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import sklearn
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "saved-model"
OUT.mkdir(exist_ok=True)

REF_YEAR = 2019  # Lab 06 defined Age = 2019 - Year; the API must use the same value
MODELS_6 = ["Mehran VXR", "Alto", "Cultus VXR", "City IVTEC",
            "Civic VTi Oriel Prosmatec", "Corolla GLI"]
FEATURES = ["Age", "KM_k", "CNG", "Model"]

# ---- 1. Load + filter exactly like Lab 06 Task 4 --------------------------------
df = pd.read_csv(ROOT / "data" / "pakistan_used_cars_clean.csv")
cars = df[df["Model"].isin(MODELS_6)
          & (df["Transaction Type"] == "Cash")
          & df["Year"].between(2005, 2018)
          & df["Fuel"].isin(["Petrol", "CNG"])
          & df["Price_lakh"].between(1, 40)
          & df["KMs Driven"].between(1000, 300000)].copy()
cars["Model"] = cars["Model"].replace({"Civic VTi Oriel Prosmatec": "Civic"})
cars["KM_k"] = cars["KMs Driven"] / 1000
cars["CNG"] = (cars["Fuel"] == "CNG").astype(int)
cars["Age"] = REF_YEAR - cars["Year"]
print("rows used:", cars.shape)  # Lab 06 printed (3828, 13)

X = cars[FEATURES]
y = cars["Price_lakh"]

# ---- 2. Pipeline = one-hot (drop first => Alto baseline) + LinearRegression ------
# Categories are sorted alphabetically, so drop='first' removes 'Alto' - same as get_dummies.
prep = ColumnTransformer(
    [("model_ohe", OneHotEncoder(drop="first", handle_unknown="error"), ["Model"])],
    remainder="passthrough",
)
pipe = Pipeline([("prep", prep), ("reg", LinearRegression())])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
pipe.fit(X_train, y_train)
pred = pipe.predict(X_test)

mae = float(mean_absolute_error(y_test, pred))
rmse = float(np.sqrt(mean_squared_error(y_test, pred)))
r2 = float(r2_score(y_test, pred))
print(f"test MAE={mae:.3f}  RMSE={rmse:.3f}  R2={r2:.3f}   (Lab 06: 1.243 / 1.831 / 0.897)")

# ---- 3. Save model + small notes for people and for the app ---------------------
joblib.dump(pipe, OUT / "model.joblib")

models_available = sorted(cars["Model"].unique().tolist())
fuel_by_model = {m: sorted(cars.loc[cars["Model"] == m, "Fuel"].unique().tolist())
                 for m in models_available}
metadata = {
    "model_name": "Used car price - Multiple Linear Regression (Lab 06 full model)",
    "saved_on": date.today().isoformat(),
    "source_data": "pakistan_used_cars_clean.csv (OLX Pakistan)",
    "target": "Price_lakh (1 lakh = 100,000 PKR)",
    "how_it_was_made": "Filter 6 models, Cash, 2005-2018, Petrol/CNG; one-hot Model "
                       "(Alto baseline); LinearRegression; 80/20 split, random_state=42",
    "age_reference_year": REF_YEAR,
    "rows_used": int(len(cars)),
    "python_version": __import__("platform").python_version(),
    "sklearn_version": sklearn.__version__,
    "pandas_version": pd.__version__,
    "joblib_version": joblib.__version__,
    "models": models_available,
    "fuel_types": ["Petrol", "CNG"],
    "year_min": 2005, "year_max": 2018,
    "km_min": 1000, "km_max": 300000,
}
(OUT / "metadata.json").write_text(json.dumps(metadata, indent=2))
(OUT / "metrics.json").write_text(json.dumps(
    {"test_mae_lakh": round(mae, 3), "test_rmse_lakh": round(rmse, 3),
     "test_r2": round(r2, 3), "n_test": int(len(y_test))}, indent=2))
(OUT / "input_schema.json").write_text(json.dumps({
    "model": {"type": "string", "allowed": models_available},
    "year": {"type": "integer", "trained_range": [2005, 2018]},
    "km": {"type": "integer", "unit": "km", "trained_range": [1000, 300000]},
    "fuel": {"type": "string", "allowed": ["Petrol", "CNG"]},
}, indent=2))
print("saved to", OUT)
