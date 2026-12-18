# Import Libraries
from pathlib import Path
import pandas as pd
from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field
from typing import Annotated,Literal
import joblib
from starlette.responses import JSONResponse

# Path
base = Path(__file__).resolve().parent.parent

# Model and Preprocessing models
model = joblib.load(base / "artifacts" / "meta_model.pkl")
encoder = joblib.load(base / "artifacts" / "frequency_encoder.pkl")
scaler = joblib.load(base / "artifacts" / "Scaler.pkl")

# Pydantic Model
class Delivery(BaseModel):
    order_item_discount_rate : Annotated[float,Field(ge=0,description='Enter Product Discount Rate')]
    order_weekend : Annotated[int,Field(Literal[1,0],description='Order was placed on weekend or not')]
    shipping_mode : Annotated[str,Field(Literal['Standard Class','Second Class','First Class','Same Day'],
                    description='Enter Shipping Mode',examples=['Standard Class','Second Class','First Class','Same Day'])]
    order_week_day : Annotated[int,Field(ge=0,le=6,description='Enter order week day 0 = sunday',examples=[0,1])]
    days_for_shipment__scheduled : Annotated[int,Field(ge=0,description='Days for shipment scheduled')]
    type : Annotated[str,Field(Literal['DEBIT', 'TRANSFER', 'CASH', 'PAYMENT'],description='Enter Payment Type',
                               examples=['DEBIT', 'TRANSFER', 'CASH', 'PAYMENT'])]
    order_hour : Annotated[int,Field(ge=0,le=23,description='Enter Order Hour',examples=[0,1])]

# FastAPI
app = FastAPI()

# Home Endpoint
@app.get('/')
def home():
    return {'message':'API for Predicting Late Deliveries'}

# Predict Endpoint
@app.post("/predict")
def predict(data : Delivery):
    try :
        info = pd.DataFrame([data.model_dump()])
        o_cols = info.select_dtypes(include=['object','category']).columns.to_list()
        n_cols = info.select_dtypes(include=['number']).columns.to_list()
        for col in o_cols:
            info[col] = info[col].map(encoder[col])
        info[n_cols] = scaler.transform(info[n_cols])
        predict = model.predict(info)[0]
        probab = model.predict_proba(info)
        return JSONResponse(status_code=200,content={'Late Delivery':int(predict),'Chances':probab[0].tolist()})
    except Exception as e:
        raise HTTPException(status_code=500, detail=f'Prediction failed:{str(e)}')