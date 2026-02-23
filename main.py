from fastapi import FastAPI, Depends, HTTPException, Request
from pydantic import BaseModel
import pickle
import pandas as pd
import logging
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security.api_key import APIKeyHeader

# ----------------------------
# SETTINGS
# ----------------------------
API_KEY = "12345"   # change later if needed
api_key_header = APIKeyHeader(name="api-key")

# ----------------------------
# LOGGING
# ----------------------------
logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ----------------------------
# FASTAPI APP
# ----------------------------
app = FastAPI()

# CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------------------------
# LOAD MODEL
# ----------------------------
model, columns = pickle.load(open("model.pkl", "rb"))

# ----------------------------
# AUTH FUNCTION
# ----------------------------
def check_api_key(api_key: str = Depends(api_key_header)):
    if api_key != API_KEY:
        logging.warning("Invalid API key attempt")
        raise HTTPException(status_code=403, detail="Invalid API Key")

# ----------------------------
# REQUEST MODEL
# ----------------------------
class InputData(BaseModel):
    experience: float
    job_role: str

# ----------------------------
# REQUEST LOGGING
# ----------------------------
@app.middleware("http")
async def log_requests(request: Request, call_next):
    logging.info(f"Request: {request.method} {request.url}")
    response = await call_next(request)
    logging.info(f"Response status: {response.status_code}")
    return response

# ----------------------------
# ROUTES
# ----------------------------
@app.get("/")
def home():
    return {"message": "FastAPI Salary Predictor Running"}

@app.post("/predict")
def predict(data: InputData, api_key: str = Depends(check_api_key)):
    try:
        input_df = pd.DataFrame([[data.experience]], columns=["experience"])
        input_df["job_role_" + data.job_role] = 1

        for col in columns:
            if col not in input_df:
                input_df[col] = 0

        pred = model.predict(input_df[columns])

        logging.info(f"Prediction success for {data.job_role} - {data.experience}")

        return {
            "job_role": data.job_role,
            "predicted_salary": float(pred[0])
        }

    except Exception as e:
        logging.error(f"Prediction error: {str(e)}")
        raise HTTPException(status_code=500, detail="Prediction failed")