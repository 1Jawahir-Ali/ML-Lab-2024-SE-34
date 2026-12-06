<div align="center">

# 🚗 Car Price
### Live used-car price estimator for Pakistan, powered by Machine Learning

[![Live App](https://img.shields.io/badge/▶_Live_App-Open-2f5bff?style=for-the-badge)](https://car-price-estimator-rho.vercel.app)
[![API Docs](https://img.shields.io/badge/Swagger-API_Docs-27d3c8?style=for-the-badge&logo=swagger&logoColor=white)](https://car-price-estimator-rho.vercel.app/docs)
[![Health](https://img.shields.io/badge/Health-Check-3ee08f?style=for-the-badge)](https://car-price-estimator-rho.vercel.app/health)

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.9.1-F7931E?logo=scikitlearn&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-backend-009688?logo=fastapi&logoColor=white)
![Vercel](https://img.shields.io/badge/Deployed_on-Vercel-000000?logo=vercel&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-CSS3-E34F26?logo=html5&logoColor=white)
![JavaScript](https://img.shields.io/badge/Vanilla-JavaScript-F7DF1E?logo=javascript&logoColor=black)

**Pick a car, move a slider, and see the estimated price update instantly.**

[🚀 Try it live](https://car-price-estimator-rho.vercel.app) · [📖 API docs](https://car-price-estimator-rho.vercel.app/docs) · [🧠 How it works](#-how-it-works) · [🔌 API reference](#-api-reference)

</div>

---

## 📑 Table of contents

- [✨ What this project does](#-what-this-project-does)
- [🎮 Try it in 30 seconds](#-try-it-in-30-seconds)
- [🧠 How it works](#-how-it-works)
- [📊 The model](#-the-model)
- [🔌 API reference](#-api-reference)
- [🖥️ The interface](#️-the-interface)
- [🗂️ Project structure](#️-project-structure)
- [💻 Run it locally](#-run-it-locally)
- [🚀 Deployment](#-deployment)
- [⚠️ Limitations](#️-limitations)
- [🎓 Academic information](#-academic-information)

---

## ✨ What this project does

Buying or selling a used car in Pakistan usually means guessing a price from OLX ads. **Car Price** turns that guess into a data-driven estimate.

You choose a **car model, year, mileage and fuel type**, and the app returns:

- 💰 an **estimated price** in PKR and lakh,
- 📏 a **likely range** (estimate ± the model's typical error),
- ⚠️ a **warning** when your inputs fall outside what the model learned from.

> It is a Lab 06 machine-learning model that Lab 07 turned into a real, usable product: **saved → served by an API → used through a website → deployed online.**

### Highlights

| | Feature |
|---|---|
| ⚡ | **Live estimates:** the price updates as you move a slider, no button needed |
| 🧊 | **Glassmorphism UI:** responsive, works on phones and desktops |
| 🛡️ | **Validated input:** bad requests are rejected by the API with clear errors |
| 📚 | **Auto-generated API docs:** try every endpoint in the browser |
| 🧪 | **Tested:** automated tests check predictions against the Lab 06 notebook |
| 🌍 | **One URL:** the website and the API are served together |

---

## 🎮 Try it in 30 seconds

**Option 1: use the website.** Open **<https://car-price-estimator-rho.vercel.app>** and try these cars. They match the Lab 06 notebook:

| Car | Year | Mileage | Fuel | Expected estimate |
|---|---|---|---|---|
| Honda Civic | 2016 | 60,000 km | Petrol | **≈ 20.01 lakh** |
| Suzuki Mehran VXR | 2012 | 90,000 km | CNG | **≈ 4.93 lakh** |
| Suzuki Cultus VXR | 2017 | 30,000 km | Petrol | **≈ 12.37 lakh** |

**Option 2: call the API from your terminal.**

```bash
curl -X POST https://car-price-estimator-rho.vercel.app/predict \
  -H "Content-Type: application/json" \
  -d '{"model":"Civic","year":2016,"km":60000,"fuel":"Petrol"}'
```

<details>
<summary><b>👀 Click to see the response</b></summary>

```json
{
  "estimate_lakh": 20.01,
  "estimate_pkr": 2001000,
  "low_lakh": 18.77,
  "high_lakh": 21.25,
  "currency": "PKR",
  "warning": null
}
```
</details>

**Option 3: use Swagger.** Open the [interactive docs](https://car-price-estimator-rho.vercel.app/docs), click **POST /predict → Try it out → Execute**.

---

## 🧠 How it works

### The big picture

```mermaid
flowchart LR
    A[👤 User<br/>fills the form] --> B[🖥️ Browser<br/>HTML + CSS + JS]
    B -- "POST /predict (JSON)" --> C[⚙️ FastAPI<br/>validates input]
    C --> D[🧠 Saved ML pipeline<br/>joblib model]
    D --> C
    C -- "price + range (JSON)" --> B
    B --> E[💰 Live estimate<br/>shown to the user]
```

### What happens on one prediction

```mermaid
sequenceDiagram
    participant U as User
    participant W as Web page (app.js)
    participant A as FastAPI
    participant M as Saved model
    U->>W: moves a slider / changes a field
    W->>W: waits 300 ms (debounce), validates
    W->>A: POST /predict {model, year, km, fuel}
    A->>A: Pydantic checks the input
    A->>A: builds features (Age, KM_k, CNG, Model)
    A->>M: pipeline.predict(row)
    M-->>A: price in lakh
    A-->>W: estimate, low, high, warning
    W-->>U: animated price + range bar
```

### The five stages of Lab 07

| # | Stage | What was done |
|---|---|---|
| 1️⃣ | **Save** | The Lab 06 model was rebuilt as **one scikit-learn pipeline** and saved with `joblib`, along with metadata and metrics |
| 2️⃣ | **Serve** | A **FastAPI** service loads the model once at startup and exposes `/options`, `/health` and `/predict` |
| 3️⃣ | **Use** | A **single-page web app** (semantic HTML, glassmorphism CSS, vanilla JS) calls the API in real time |
| 4️⃣ | **Test** | Automated tests confirm the predictions equal the notebook's and that bad inputs are rejected |
| 5️⃣ | **Deploy** | The whole app is deployed on **Vercel** under one public URL |

<details>
<summary><b>🤔 Why save a whole pipeline instead of just the regression model?</b></summary>

A regression model only understands numbers, but the car model (Civic, Alto, …) is text. The pipeline bundles the **one-hot encoding step** and the **linear regression** together. If only the regressor were saved, the API would have to repeat the encoding by hand, and any mismatch would silently produce wrong prices.
</details>

<details>
<summary><b>🔁 What is "training-serving skew", and how was it avoided?</b></summary>

It happens when the data is prepared differently in training than in the live app. Here, `Age = 2020 − Year` is computed identically in both places (the reference year is stored in `metadata.json`), and the tests prove the API reproduces the notebook's results.
</details>

---

## 📊 The model

| | |
|---|---|
| **Algorithm** | Multiple Linear Regression (`LinearRegression`) |
| **Target** | `Price_lakh` (1 lakh = 100,000 PKR) |
| **Data** | OLX Pakistan used-car ads (`pakistan_used_cars_clean.csv`), **3,828 cleaned rows** |
| **Cars covered** | Suzuki Alto, Mehran VXR, Cultus VXR · Honda City IVTEC, Civic · Toyota Corolla GLI |
| **Filters** | Cash ads · years 2005–2018 · Petrol/CNG · price 1–40 lakh · 1,000–300,000 km |
| **Split** | 80% train / 20% test (`random_state=42`) |

### Features

| Feature | Meaning |
|---|---|
| `Age` | `2020 − Year` of the car |
| `KM_k` | Mileage in thousands of km |
| `CNG` | 1 if the car runs on CNG, otherwise 0 |
| `Model` | One-hot encoded car model (**Alto is the baseline**) |

### Results on unseen (test) cars

| Metric | Value | In plain words |
|---|---|---|
| **MAE** | **1.243 lakh** | a typical estimate is off by about 1.24 lakh |
| **RMSE** | **1.831 lakh** | like MAE, but punishes big mistakes more |
| **R²** | **0.897** | the model explains about 90% of the price variation |

<details>
<summary><b>🔬 What the model learned (coefficients)</b></summary>

Intercept = **14.4986** lakh (an Alto, age 0, 0 km, Petrol).

| Effect | Coefficient | Meaning (other things equal) |
|---|---|---|
| Honda Civic vs Alto | **+8.93** | about 8.9 lakh more expensive |
| Toyota Corolla GLI vs Alto | **+6.83** | about 6.8 lakh more |
| Honda City IVTEC vs Alto | **+5.21** | about 5.2 lakh more |
| Suzuki Cultus VXR vs Alto | **+0.26** | roughly the same as an Alto |
| Suzuki Mehran VXR vs Alto | **−2.98** | about 3 lakh cheaper |
| Each extra year of age | **−0.679** | loses about 68,000 PKR per year |
| Each extra 1,000 km | **−0.0118** | loses about 1,200 PKR per 1,000 km |
| CNG vs Petrol | **−0.102** | about 10,000 PKR cheaper |
</details>

---

## 🔌 API reference

Base URL: `https://car-price-estimator-rho.vercel.app`

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | [`/health`](https://car-price-estimator-rho.vercel.app/health) | Is the API up and the model loaded? |
| `GET` | [`/options`](https://car-price-estimator-rho.vercel.app/options) | Valid car models, fuel types, ranges and model accuracy |
| `POST` | `/predict` | Estimate a price from car details |
| `GET` | [`/docs`](https://car-price-estimator-rho.vercel.app/docs) | Interactive Swagger documentation |

### `POST /predict`

**Request body**

| Field | Type | Allowed values |
|---|---|---|
| `model` | string | `Alto`, `City IVTEC`, `Civic`, `Corolla GLI`, `Cultus VXR`, `Mehran VXR` |
| `year` | integer | 1990 – 2025 (best accuracy 2005–2018) |
| `km` | integer | 0 – 2,000,000 |
| `fuel` | string | `Petrol` or `CNG` |

**Response**

| Field | Meaning |
|---|---|
| `estimate_lakh` | Estimated price in lakh |
| `estimate_pkr` | Estimated price in PKR (rounded to the nearest 1,000) |
| `low_lakh` / `high_lakh` | Estimate minus / plus the model's typical error (MAE) |
| `warning` | Text if the year or mileage is outside the training range, else `null` |

<details>
<summary><b>❌ Error handling</b></summary>

| Status | When | Example |
|---|---|---|
| `200` | Valid request | price returned |
| `422` | Input failed validation | unknown model such as `"Ferrari"`, negative mileage, missing field |
| `500` | Unexpected server error | a safe message is returned; details are only logged, never shown to the user |
</details>

<details>
<summary><b>🧪 More curl examples</b></summary>

```bash
# A CNG Mehran
curl -X POST https://car-price-estimator-rho.vercel.app/predict \
  -H "Content-Type: application/json" \
  -d '{"model":"Mehran VXR","year":2012,"km":90000,"fuel":"CNG"}'

# Out-of-range year: you will get a warning in the response
curl -X POST https://car-price-estimator-rho.vercel.app/predict \
  -H "Content-Type: application/json" \
  -d '{"model":"Civic","year":1995,"km":60000,"fuel":"Petrol"}'

# Invalid model: returns HTTP 422
curl -X POST https://car-price-estimator-rho.vercel.app/predict \
  -H "Content-Type: application/json" \
  -d '{"model":"Ferrari","year":2016,"km":60000,"fuel":"Petrol"}'
```
</details>

---

## 🖥️ The interface

A **single-page application** with a glassmorphism design. The presentation (CSS) and the behaviour (JavaScript) are kept in separate files.

| Capability | How it works |
|---|---|
| **Live calculation** | Any change starts a 300 ms timer (*debouncing*); the API is called once you pause |
| **No stale answers** | A newer request cancels an older one (`AbortController`) |
| **Synced controls** | Each number box and slider stay linked |
| **Visual feedback** | Animated price, range bar, Low / High / Model-error tiles, Live / Calculating / Offline chip |
| **Accessible** | Semantic tags, labelled inputs, `<output>` for the price, keyboard focus styles, reduced-motion support |
| **Responsive** | Two columns on desktop, one column on phones |

---

## 🗂️ Project structure

```text
car-price-estimator/
├── 📓 train_and_save.py        # rebuilds the Lab 06 model and saves it
├── 📦 saved-model/
│   ├── model.joblib            # the trained pipeline
│   ├── metadata.json           # how it was made + library versions
│   ├── metrics.json            # MAE, RMSE, R²
│   └── input_schema.json       # allowed inputs
├── ⚙️ api/
│   ├── main.py                 # FastAPI routes + serves the website
│   ├── schemas.py              # Pydantic input validation
│   └── service.py              # builds features and runs the model
├── 🎨 ui/
│   ├── index.html              # semantic structure
│   ├── styles.css              # glassmorphism design
│   └── app.js                  # live-calculation behaviour
├── 🧪 tests/test_api.py        # 9 automated tests
├── 📊 data/pakistan_used_cars_clean.csv
└── 📄 requirements.txt         # pinned versions
```

> Your repository may also contain Vercel configuration files (for example `vercel.json`) that are not listed here.

---

## 💻 Run it locally

```bash
# 1. Clone and enter the project
git clone <your-repository-url>
cd car-price-estimator

# 2. Create a virtual environment
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate

# 3. Install the exact tested versions
pip install -r requirements.txt

# 4. (Optional) re-create the saved model
python train_and_save.py

# 5. Start the app
uvicorn api.main:app --reload
```

Then open **<http://127.0.0.1:8000>** for the website and **<http://127.0.0.1:8000/docs>** for the API docs.

**Run the tests**

```bash
pip install pytest httpx
pytest
```

<details>
<summary><b>✅ What the tests check</b></summary>

- `/health` reports the model is loaded
- `/options` lists the correct cars and fuel types
- The three Lab 06 cars return **20.01 / 4.93 / 12.37 lakh**
- An unknown model, negative mileage and missing fields are rejected (422)
- An out-of-range year returns a warning
- The web page is served
</details>

---

## 🚀 Deployment

The app is deployed on **[Vercel](https://vercel.com)**. One public URL serves **both** the website and the API, so no extra cross-origin (CORS) setup is needed.

| Item | Value |
|---|---|
| Platform | Vercel |
| Live URL | <https://car-price-estimator-rho.vercel.app> |
| Health check | <https://car-price-estimator-rho.vercel.app/health> |

> 📌 **Important:** `requirements.txt` pins **scikit-learn 1.9.1**, the version that saved the model. Always load the model with the same version, or loading may fail.

---

## ⚠️ Limitations

<details>
<summary><b>What this estimate does <u>not</u> know</b></summary>

- **It is a guide, not a guaranteed price.** The typical error is about 1.24 lakh.
- It uses **asking prices from ads**, not final sale prices.
- It ignores **condition, variant/trim, accident history, colour and city**.
- It assumes **one common depreciation rate** for every car; only the starting level differs by model.
- It covers **only 6 models** and **years 2005–2018**; other inputs trigger a warning.
- The "likely range" is the estimate ± MAE, **not** a statistical confidence interval.
</details>

**Ideas for the future:** add more cars and cities, try tree-based models, add variant/condition features, and monitor errors after deployment.

---

## 🎓 Academic information

| | |
|---|---|
| 👨‍🎓 **Student** | Jawahir Ali |
| 🆔 **Roll No** | 2024-SE-34 |
| 📘 **Course** | CS-3105 Machine Learning |
| 🏫 **University** | University of Azad Jammu & Kashmir |
| 🧪 **Labs** | **Lab 06**: Multiple Linear Regression model · **Lab 07**: Making a Model Usable |

<div align="center">

---

**Developed by Jawahir Ali** · Software Engineering Student

⭐ *If you found this project useful, consider giving it a star!*

</div>
