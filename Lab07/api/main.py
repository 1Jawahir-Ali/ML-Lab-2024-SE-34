import logging
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles

from . import service
from .schemas import CarIn, PredictionOut

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("car-api")

app = FastAPI(title="Used Car Price API", version="1.0",
              description="Lab 07 - serves the Lab 06 multiple linear regression model.")


@app.get("/health")
def health():
    """Is the API up and the model loaded?"""
    return {"status": "ok", "model_loaded": service.model is not None}


@app.get("/options")
def options():
    """Valid choices for the form."""
    m = service.meta
    return {"models": m["models"], "fuel_types": m["fuel_types"],
            "year_min": m["year_min"], "year_max": m["year_max"],
            "km_min": m["km_min"], "km_max": m["km_max"],
            "mae_lakh": service.metrics["test_mae_lakh"],
            "r2": service.metrics["test_r2"]}


@app.post("/predict", response_model=PredictionOut)
def predict(car: CarIn):
    """Receive car details, check them (Pydantic), ask the saved model, return the price."""
    try:
        result = service.predict(car.model_dump())
    except Exception:
        log.exception("prediction failed")  # technical failure -> recorded for the team
        raise HTTPException(status_code=500, detail="Prediction failed. Please try again later.")
    log.info("prediction ok model=%s year=%s", car.model, car.year)  # no private data logged
    return result


# Serve the website from the same service -> one URL. Mounted LAST so API routes win.
UI_DIR = Path(__file__).resolve().parent.parent / "ui"
app.mount("/", StaticFiles(directory=UI_DIR, html=True), name="ui")
