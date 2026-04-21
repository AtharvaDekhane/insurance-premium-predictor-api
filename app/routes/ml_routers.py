import pandas as pd
import pickle
from fastapi import APIRouter

from app.schemas.schemas import PredictRequest
from app.utils.helper import load_model

router = APIRouter(prefix="/predict", tags=["Prediction"])

@router.post("/predict")
def predict_premium(payload: PredictRequest):

    df = pd.DataFrame([{
        "bmi": payload.bmi,
        "age_group": payload.age_group,
        "lifestyle_risk": payload.lifestyle_risk,
        "city_tier": payload.city_tier,
        "income_lpa": payload.income_lpa,
        "occupation": payload.occupation
    }])

    model = load_model()
    prediction = model.predict(df)[0]

    return {"prediction": prediction}