# Lab 08 · Logistic Regression (Titanic Survival)

Predict a yes/no outcome on real data: prepare the data, turn a weighted sum into a probability with the sigmoid, train a logistic regression model, and judge it with the confusion matrix, precision, recall, F1 and the decision threshold.

## Dataset

`titanic.csv` contains 891 passengers of the RMS Titanic (April 1912), the public Kaggle training set.

- **Target:** `Survived` (1 = survived, 0 = did not survive)
- **Features used:** `Pclass`, `Sex` (encoded as `Sex_male`), `Age`, `Fare`
- **Columns dropped:** `PassengerId`, `Name`, `Ticket`, `Cabin`, `SibSp`, `Parch`, `Embarked`

**Requirements:** Python 3, `numpy`, `pandas`, `matplotlib`, `scikit-learn`.

The split uses `random_state=42` and `stratify=y`, so the results are reproducible.

## Tasks Covered

| Task | Description |
|---|---|
| 1 | Load and explore: shape, survivors, survival rate by Sex and Pclass (bar charts), missing values |
| 2 | Prepare the data: fill `Age` with the median, one-hot encode `Sex` (`Sex_male`) |
| 3 | Sigmoid function written by hand with `np.exp`, probabilities for a woman and a man |
| 4 | Stratified 80/20 train-test split and the "always did not survive" baseline |
| 5 | Logistic regression on `Fare` only |
| 6 | Four-feature model, coefficients, confusion matrix at threshold 0.5 |
| 7 | Accuracy, precision, recall, F1 and log loss by formula, checked with `sklearn.metrics` |
| 8 | Threshold comparison table for 0.5, 0.4 and 0.3 |
| 9 | Predictions for two new passengers |
| 10 | Written reflection |

## Results

**Data exploration**

- 342 of 891 passengers survived (38.4%).
- Survival rate: women 74.2%, men 18.9%; 1st class 63.0%, 2nd class 47.3%, 3rd class 24.2%.
- Missing values: `Age` 177, `Cabin` 687, `Embarked` 2.

**Data preparation**

- Median age = 28.0. The prepared data has shape (891, 5) with 0 missing values.

**Split and baseline**

- 712 training rows, 179 test rows, 69 survivors in the test set.
- Baseline ("nobody survived"): accuracy 0.615, recall 0.000.

**Fare-only model**

- b₀ = −0.995, b₁ = 0.0171.
- P(survive) for fares 10 / 50 / 100: 0.305 / 0.465 / 0.672.
- Test accuracy 0.637, recall 0.217.

**Four-feature model (threshold 0.5)**

- Coefficients: Pclass −1.118, Sex_male −2.510, Age −0.034, Fare +0.0013 (intercept 4.506).
- Confusion matrix `[[TN, FP], [FN, TP]]` = `[[94, 16], [22, 47]]`.

| Metric | Value |
|---|---|
| Accuracy | 0.788 |
| Precision | 0.746 |
| Recall | 0.681 |
| F1 | 0.712 |
| Log loss | 0.477 (fare-only model: 0.655) |

**Threshold comparison**

| Threshold | TP | FP | FN | TN | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|---|---|---|---|
| 0.5 | 47 | 16 | 22 | 94 | 0.788 | 0.746 | 0.681 | 0.712 |
| 0.4 | 54 | 23 | 15 | 87 | 0.788 | 0.701 | 0.783 | 0.740 |
| 0.3 | 56 | 30 | 13 | 80 | 0.760 | 0.651 | 0.812 | 0.723 |

**New passengers**

- 3rd-class man, age 20, fare 7.25 → P(survive) = 0.117
- 1st-class woman, age 17, fare 100 → P(survive) = 0.950

## Key Takeaways

- Being male, travelling in a lower class and being older all lower the chance of survival. Sex has the strongest effect.
- Accuracy alone is misleading: the useless baseline scores 61.5% accuracy but finds no survivors.
- Lowering the threshold increases recall (finds more survivors) but reduces precision (more false alarms). The right threshold depends on which mistake is worse.
- Data preparation (filling missing `Age`, encoding `Sex`, dropping unhelpful columns) is required before the model can be trained.

## Tools

Python, NumPy, pandas, matplotlib, scikit-learn.
