from fastapi import APIRouter
from engine import run_pipeline

router = APIRouter()

@router.get("/predict")
def predict():
    return run_pipeline()