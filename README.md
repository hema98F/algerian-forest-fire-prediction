# Algerian Forest Fire Prediction

## Project Overview

This project uses Machine Learning to predict the Fire Weather Index (FWI) based on weather conditions in two regions of Algeria: Bejaia and Sidi-Bel Abbes.

The project includes data analysis, feature engineering, model training, evaluation, hyperparameter tuning, and a Streamlit web application.

## Tech Stack

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib
- Jupyter Notebook

## Project Structure

```text
algerian-forest-fire-prediction/
│
├── app/
│   └── app.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│   └── random_forest_model.pkl
│
├── notebooks/
│   └── 01_data_understanding.ipynb
│
├── src/
│   └── predict.py
│
├── tests/
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Machine Learning Workflow

1. Data collection and loading
2. Data cleaning and preprocessing
3. Exploratory Data Analysis (EDA)
4. Feature engineering
5. Train-test splitting
6. Feature scaling and encoding
7. Model training
8. Model evaluation
9. Hyperparameter tuning using GridSearchCV and RandomizedSearchCV
10. Model saving and prediction

## Models Evaluated

- Linear Regression
- Random Forest Regressor
- Decision Tree Regressor
- Ridge Regression
- Lasso Regression

## Best Model

Random Forest Regressor with hyperparameter tuning.

### Test Results

| Metric | Score |
|---|---:|
| MAE | 1.85 |
| MSE | 7.35 |
| RMSE | 2.71 |
| R² Score | 0.7575 |

## Run Locally

### 1. Clone the repository

```bash
git clone YOUR_GITLAB_REPOSITORY_URL
```

### 2. Navigate into the project

```bash
cd algerian-forest-fire-prediction
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app/app.py
```

## Future Improvements

- Improve model generalization.
- Add more model evaluation and testing.
- Improve the Streamlit interface.
- Deploy the application.

## Author

Machine Learning Project – Algerian Forest Fire Prediction