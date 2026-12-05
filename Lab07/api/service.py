"""Loads the saved pipeline ONCE at startup and turns a request into a price."""
import json
import logging
from pathlib import Path

import joblib
import pandas as pd

log = logging.getLogger("car-api")
BASE = Path(__file__).resolve().parent.parent / "saved-model"

model = joblib.load(BASE / "model.joblib")
meta = json.loads((BASE / "metadata.json").read_text())
metrics = json.loads((BASE / "metrics.json").read_text())


def predict(car: dict) -> dict:
    # Same feature engineering as Lab 06: Age = 2019 - Year, KM_k = km / 1000, CNG = 0/1
    row = pd.DataFrame([{
        "Age": meta["age_reference_year"] - car["year"],
        "KM_k": car["km"] / 1000,
        "CNG": int(car["fuel"] == "CNG"),
        "Model": car["model"],
    }])
    price = max(float(model.predict(row)[0]), 0.0)
    mae = metrics["test_mae_lakh"]

    notes = []
    if not meta["year_min"] <= car["year"] <= meta["year_max"]:
        notes.append(f"Year is outside {meta['year_min']}-{meta['year_max']}, "
                     "the range the model learned from.")
    if not meta["km_min"] <= car["km"] <= meta["km_max"]:
        notes.append(f"Mileage is outside {meta['km_min']:,}-{meta['km_max']:,} km, "
                     "the range the model learned from.")
    warning = " ".join(notes) + " Treat this estimate as unreliable." if notes else None

    return {
        "estimate_lakh": round(price, 2),
        "estimate_pkr": int(round(price * 100_000, -3)),
        "low_lakh": round(max(price - mae, 0), 2),
        "high_lakh": round(price + mae, 2),
        "currency": "PKR",
        "warning": warning,
    }
