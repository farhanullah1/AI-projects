from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import numpy as np
import pandas as pd
from pydantic import BaseModel
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.multioutput import MultiOutputRegressor

app = FastAPI()

# Allow Lovable & browser requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_methods=['*'],
    allow_headers=['*'],
)

# 1. Load CSV and train ML model on server start
df = pd.read_csv('blood_glucose_level.csv')
X = df[['Age', 'Diastolic_BP', 'Systolic_BP', 'Heart_Rate', 'Body_Temperature']]
Y = pd.DataFrame({
    'Day_1': df['Blood_Glucose_Level'],
    'Day_2': df['Blood_Glucose_Level'] + np.random.normal(1.5, 2.5, len(df)),
    'Day_3': df['Blood_Glucose_Level'] + np.random.normal(3.0, 4.0, len(df)),
    'Day_4': df['Blood_Glucose_Level'] + np.random.normal(5.0, 5.0, len(df)),
    'Day_5': df['Blood_Glucose_Level'] + np.random.normal(7.5, 6.0, len(df)),
})
model = MultiOutputRegressor(GradientBoostingRegressor(random_state=42)).fit(
    X, Y
)


# --- DATA MODELS ---
class PatientData(BaseModel):
  age: float
  systolic_bp: float
  diastolic_bp: float
  heart_rate: float
  body_temperature: float


class RiskRequest(BaseModel):
  avg_glucose: float


# --- API ENDPOINTS ---


# Existing prediction route
@app.post('/predict')
def predict(data: PatientData):
  inp = pd.DataFrame(
      [[
          data.age,
          data.diastolic_bp,
          data.systolic_bp,
          data.heart_rate,
          data.body_temperature,
      ]],
      columns=[
          'Age',
          'Diastolic_BP',
          'Systolic_BP',
          'Heart_Rate',
          'Body_Temperature',
      ],
  )
  preds = model.predict(inp)[0]
  return {f'day_{i+1}': round(float(v), 2) for i, v in enumerate(preds)}


# NEW: Added risk assessment route right here!
@app.post('/risk-assessment')
def risk_assessment(data: RiskRequest):
  avg = data.avg_glucose
  if avg > 200:
    status = 'Critical Risk'
    recommendation = (
        'Immediate physician consultation advised. High risk of hyper-glycemic'
        ' state.'
    )
  elif avg > 140:
    status = 'Moderate Risk'
    recommendation = (
        'Monitor daily meal intakes and increase daily physical activity.'
    )
  else:
    status = 'Optimal'
    recommendation = (
        'Fasting glucose within healthy targets. Maintain routine.'
    )

  return {'status': status, 'recommendation': recommendation}git init