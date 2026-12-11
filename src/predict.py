import joblib
import pandas as pd
from pathlib import Path

# Locate and load the saved model
BASE_DIR = Path(__file__).resolve().parents[1]
MODEL_PATH = BASE_DIR / "models" / "random_forest_model.pkl"

model = joblib.load(MODEL_PATH)


def predict_fwi(temperature, rh, ws, rain, region):

    input_data = pd.DataFrame({
        'Temperature': [temperature],
        'RH': [rh],
        'Ws': [ws],
        'Rain': [rain],
        'Region': [region]
    })

    prediction = model.predict(input_data)

    return prediction[0]


if __name__ == "__main__":
    result = predict_fwi(
        temperature=32,
        rh=60,
        ws=15,
        rain=0.5,
        region="Bejaia"
    )

    print("Predicted FWI:", round(result, 2))