import joblib
import io
import pandas as pd
from fastapi import FastAPI,HTTPException ,UploadFile, File
from fastapi.responses import StreamingResponse
from pydantic import BaseModel,Field

app = FastAPI()

model = joblib.load("house_price_model.joblib")
features = joblib.load("house_features.joblib")

#input Schema
class HouseFeatures(BaseModel):
    MedInc: float = Field(gt=0, description="Median income of Neighborhood")
    HouseAge: float = Field(ge=0, description="Average age of the house in the block")
    AveRooms: float = Field(gt=0, description="Average number of rooms")
    AveBedrms: float = Field(gt=0, description="Average number of bedrooms")
    Population: float = Field(gt=0, description="Total Population of the neighborhood")
    AveOccup: float = Field(gt=0, description="Average number of occupants")
    Latitude: float = Field(ge=32, le=42, description="Latitude of the location")
    Longitude: float = Field(ge=-125, le=-114, description="Longitude of the location") 

#home
@app.get("/")
def home():
    return {"message": "California House Price Prediction API",
            "status": "running",
            "endpoints": "send POST request to /predict"
            }
@app.post("/health")
def health():
    return {
        "status": "running",
        "model": "RandomForestRegressor",
        "features": features,
        "avg_error": "$39,000"
    }

#prediction
@app.post("/predict")
def predict(house:HouseFeatures):
    try:
        input_data = pd.DataFrame([{
            
            "MedInc": house.MedInc,
            "HouseAge": house.HouseAge,
            "AveRooms": house.AveRooms,
            "AveBedrms": house.AveBedrms,
            "Population": house.Population,
            "AveOccup": house.AveOccup,
            "Latitude": house.Latitude,
            "Longitude": house.Longitude
        }])

        predicted = model.predict(input_data)[0]
        price_usd = predicted * 100000

        return {
            "predicted_price": f"${price_usd:,.0f}",
            "predicted_price_short": f"${predicted:,.2f} hundred thousands",
            "confidence_range":f"${price_usd - 39000:,.0f} to ${price_usd + 39000:,.0f}"
        }
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Prediction failed: {str(e)}"
            )
    
@app.post("/predict-file")
async def predict_file(file: UploadFile = File(...)):
    if not file.filename.endswith('.csv'):
        raise HTTPException(
            status_code=400, 
            detail="Please upload a CSV file only."
        )

    contents = await file.read()

    df = pd.read_csv(io.BytesIO((contents)))

    required_columns = [
        'MedInc', 'HouseAge', 'AveRooms', 'AveBedrms',
        'Population', 'AveOccup', 'Latitude', 'Longitude'
    ]

    missing_columns = [
        col for col in required_columns 
        if col not in df.columns
    ]

    if missing_columns:
        raise HTTPException(
            status_code=400, 
            detail=f"Missing required columns: {', '.join(missing_columns)}"
        )
    
    if len(df) == 0:
        raise HTTPException(
            status_code=400, 
            detail="The uploaded CSV file is empty."
        )
    
    try:
        predictions = model.predict(df[required_columns])

        df["predicted_price_usd"] = predictions * 100000

        df["predicted_price_usd"] = df["predicted_price_usd"].apply(lambda x: f"${x:,.0f}")
        
        output = df.to_csv(index=False)

        return StreamingResponse(
            io.StringIO(output),
            media_type="text/csv",
            headers={
                "Content-Disposition": "attachment; filename=predictions.csv"
                }
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Prediction failed: {str(e)}"
        )
    