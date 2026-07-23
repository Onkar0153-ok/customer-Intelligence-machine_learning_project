from fastapi import FastAPI, HTTPException

from api.schemas import CustomerInput
from src.predict import predict_customer
from src.database import save_prediction


app = FastAPI(
    title="Customer Intelligence Platform",
    description="Predict customer segments using K-Means clustering",
    version="1.0.0"
)


@app.get("/")
def home():

    return {
        "message": "Customer Intelligence Platform API",
        "status": "running"
    }


@app.post(
    "/predict",
    summary="Predict Customer Segment",
    description="Predicts the customer segment using the trained K-Means model and stores the prediction in PostgreSQL."
)
def predict(data: CustomerInput):

    try:

        result = predict_customer(
            age=data.Age,
            income=data.Income,
            spending=data.total_spending,
            purchases=data.Total_purchases,
            children=data.Children
        )


        save_prediction(
            age=data.Age,
            income=data.Income,
            spending=data.total_spending,
            purchases=data.Total_purchases,
            children=data.Children,
            cluster=result["Cluster"],
            segment=result["Segment"]
        )


        return result


    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(error)}"
        )