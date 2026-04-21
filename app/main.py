from fastapi import FastAPI
from app.routes.ml_routers import router as predict_router

app = FastAPI(
    title="Insurance Premium Prediction API",
    description="Predict insurance premium category using ML model",
    version="1.0.0"
)

app.include_router(predict_router)

@app.get("/")
def home():
    return {"message": "API is running 🚀"}