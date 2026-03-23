"""
Student Career Prediction System — FastAPI Backend
POST /predict  →  accepts student data, returns predicted career domain.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from schemas import StudentInput, PredictionResponse
from model import predict, get_model
from utils import student_input_to_dict

app = FastAPI(
    title="Student Career Prediction API",
    description="Predicts career domain based on academic and personality features.",
    version="1.0.0"
)

# Allow frontend (file:// or localhost) to call the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["POST", "GET"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def startup_event():
    """Pre-load model on startup to avoid cold-start latency."""
    try:
        get_model()
        print("✅ Model loaded successfully.")
    except FileNotFoundError as e:
        print(f"⚠️  {e}")


@app.get("/")
def root():
    return {"status": "running", "message": "Student Career Prediction API is live."}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict", response_model=PredictionResponse)
def predict_career(student: StudentInput):
    """
    Predict career domain for a student.

    Input: StudentInput (see schemas.py for all fields and valid values).
    Output: { predicted_domain, domain_code, confidence }
    """
    try:
        feature_dict = student_input_to_dict(student)
        result = predict(feature_dict)
        return PredictionResponse(**result)
    except FileNotFoundError as e:
        raise HTTPException(status_code=503, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")


@app.exception_handler(422)
async def validation_exception_handler(request, exc):
    return JSONResponse(
        status_code=422,
        content={"error": "Validation failed", "details": exc.errors()}
    )
