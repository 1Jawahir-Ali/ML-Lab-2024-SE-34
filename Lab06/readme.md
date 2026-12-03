# Lab 06 · Multiple Linear Regression
## Overview
This lab extends the Lab 05 simple regression (price from age) to multiple linear regression on real OLX Pakistan used-car ads.

- **Part A:** Corolla GLI with two numeric features (`Age`, `KM_k`). The normal equation b = (XᵀX)⁻¹Xᵀy is solved by hand in NumPy and checked against scikit-learn.
- **Part B:** Six popular cars (Mehran VXR, Alto, Cultus VXR, City IVTEC, Civic, Corolla GLI) with one-hot encoded car model and fuel type. Age only is compared with all features on the same test set.

## Files

| File | Description |
|------|-------------|
| `Lab06.ipynb` | Completed notebook with code, outputs and written answers |
| `pakistan_used_cars_clean.csv` | Cleaned OLX Pakistan used-car ads (same file as Lab 05) |
| `README.md` | This file |

## How to Run

1. Put `pakistan_used_cars_clean.csv` in the same folder as `Lab06.ipynb` (in Colab: folder icon, then Upload).
2. Open the notebook in Jupyter or Google Colab (Python 3.9+).
3. Choose **Runtime → Restart and run all**.

**Libraries:** NumPy, pandas, matplotlib, scikit-learn.

## Tasks

| Task | Content |
|------|---------|
| 1 | Filter Corolla GLI ads, add `KM_k`, correlation table, scatter plots |
| 2 | Normal equation in NumPy (column of 1s, XᵀX, Xᵀy, inverse) and match with `LinearRegression` |
| 3 | Age only vs km only vs Age + km: coefficients, test MAE, test R² |
| 4 | Filter the six cars, add `KM_k` and `CNG`, ads and median price per model |
| 5 | One-hot encoding with `drop_first=True` and one 80/20 split (`random_state=42`) |
| 6 | Full model coefficients, Age only vs all features (test MAE, RMSE, R²) |
| 7 | Residual plot, five largest errors, predictions for three new cars |
| 8 | Written reflection |

## Method Notes

- **Normal equation:** b = (XᵀX)⁻¹Xᵀy, computed with `np.linalg.inv` and `@` on the training data only. It gives the same coefficients as `LinearRegression` (`np.allclose` is True).
- **One-hot encoding:** `pd.get_dummies(..., drop_first=True, dtype=int)`. Alto is the baseline. Keeping all columns would cause the dummy variable trap (XᵀX not invertible).
- **Fair comparison:** one split (`random_state=42`) is used for every model, and all metrics are computed on the test set.
- **New predictions:** new rows are encoded with `get_dummies` and then `.reindex(columns=X.columns, fill_value=0)` so the columns match training.

## Key Results (fill in from your run)

| Check | Expected (handout) | Mine |
|-------|--------------------|------|
| Corolla GLI ads (T1a) | 719 | |
| b = [b₀, b_Age, b_KM_k] (T2c) | [23.68, −0.990, −0.0115] | |
| Six-car ads (T4a) | 3,828 | |
| Train / test split (T5c) | 3,062 / 766 | |
| Age only: test MAE / R² (T6b) | 3.08 / 0.54 | |
| All features: test MAE / R² (T6b) | 1.24 / 0.90 | |
| Model_Civic coefficient (T6a) | about 8.93 | |
| 2016 Civic prediction (T7c) | about 20.0 lakh | |

## Main Findings

- Age is the strongest single predictor of price. Age and km are correlated (r about 0.69), so adding km to age helps little.
- Adding car model, km and fuel cut the typical error (test MAE) from about 3.1 to 1.2 lakh, and R² rose from 0.54 to 0.90.
- Each coefficient is interpreted *holding the other features fixed*. Model coefficients are lakh more or less than the Alto baseline.
- Limitation: the model assumes one common age slope for all car models.

## Submission

Repository: `ML-Lab-2024-SE-34`, folder `Lab06/Lab06`, file `Lab06.ipynb`. Deadline: as announced in class (11:59 PM PKT).
