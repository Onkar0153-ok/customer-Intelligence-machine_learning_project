import logging
from pathlib import Path

import joblib
import pandas as pd


# =========================
# Logging
# =========================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


# =========================
# Project Paths
# =========================

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "kmeans_model.pkl"
SCALER_PATH = BASE_DIR / "models" / "scaler.pkl"


# =========================
# Load Model and Scaler
# =========================

kmeans = joblib.load(MODEL_PATH)

scaler = joblib.load(SCALER_PATH)

logger.info("KMeans model and scaler loaded successfully")


# =========================
# Cluster Names
# =========================

cluster_names = {
    0: "Family Budget Shoppers",
    1: "VIP / Premium Customers",
    2: "Loyal High-Value Customers",
    3: "Budget-Conscious Customers"
}


# =========================
# Prediction Function
# =========================

def predict_customer(
    age,
    income,
    spending,
    purchases,
    children
):

    data = pd.DataFrame({
        "Age": [age],
        "Income": [income],
        "total_spending": [spending],
        "Total_purchases": [purchases],
        "Children": [children]
    })

    data_scaled = scaler.transform(data)

    cluster = kmeans.predict(data_scaled)[0]

    logger.info(
        "Customer assigned to cluster %s",
        cluster
    )

    return {
        "Cluster": int(cluster),
        "Segment": cluster_names[int(cluster)]
    }


# =========================
# Local Test
# =========================

if __name__ == "__main__":

    result = predict_customer(
        age=22,
        income=10500,
        spending=1200,
        purchases=1,
        children=0
    )

    print(result)