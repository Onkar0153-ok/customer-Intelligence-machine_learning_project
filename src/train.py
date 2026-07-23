import os
import logging
import pandas as pd
import joblib

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

from src.preprocessing import preprocess_data


# =========================
# Logging Configuration
# =========================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


# =========================
# Paths
# =========================

DATA_PATH = "data/marketing_campaign1.csv"
MODEL_DIR = "models"

MODEL_PATH = os.path.join(
    MODEL_DIR,
    "kmeans_model.pkl"
)

SCALER_PATH = os.path.join(
    MODEL_DIR,
    "scaler.pkl"
)


# =========================
# Load Dataset
# =========================

logger.info("Loading dataset...")

df = pd.read_csv(
    DATA_PATH,
    sep=","
)

logger.info(
    "Dataset loaded successfully. Shape: %s",
    df.shape
)


# =========================
# Preprocessing
# =========================

logger.info("Preprocessing data...")

df = preprocess_data(df)

logger.info(
    "Preprocessing completed. Shape: %s",
    df.shape
)


# =========================
# Feature Selection
# =========================

features = [
    "Age",
    "Income",
    "total_spending",
    "Total_purchases",
    "Children"
]

X = df[features]

logger.info(
    "Selected features: %s",
    features
)


# =========================
# Feature Scaling
# =========================

logger.info("Scaling features...")

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)


# =========================
# Train KMeans Model
# =========================

logger.info("Training KMeans model...")

kmeans = KMeans(
    n_clusters=4,
    random_state=42,
    n_init=10
)

kmeans.fit(X_scaled)


# =========================
# Cluster Profiling
# =========================

df["Cluster"] = kmeans.labels_

cluster_profile = df.groupby(
    "Cluster"
)[features].mean()

logger.info("Cluster profiling completed")

print("\nCluster Profile:")
print(cluster_profile)


# =========================
# Save Model and Scaler
# =========================

os.makedirs(
    MODEL_DIR,
    exist_ok=True
)

joblib.dump(
    kmeans,
    MODEL_PATH
)

joblib.dump(
    scaler,
    SCALER_PATH
)


logger.info(
    "KMeans model saved to %s",
    MODEL_PATH
)

logger.info(
    "Scaler saved to %s",
    SCALER_PATH
)

logger.info(
    "Model training completed successfully"
)