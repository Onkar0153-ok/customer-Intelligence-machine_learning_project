# 🚀 Customer Intelligence Platform

An end-to-end Machine Learning application that segments customers into meaningful business groups using **K-Means Clustering**. The platform exposes predictions through a **FastAPI REST API**, stores prediction history in **PostgreSQL**, and is fully containerized using **Docker** and **Docker Compose**.

---

## 📌 Overview

Understanding customer behavior is essential for businesses to improve customer retention, personalize marketing campaigns, and optimize sales strategies.

This project builds a complete customer intelligence system that classifies customers into meaningful business segments based on purchasing behavior. Unlike a traditional machine learning notebook, this project demonstrates the complete lifecycle of deploying an ML model as a production-ready application.

---

## ✨ Features

- Customer Segmentation using K-Means Clustering
- Data Cleaning & Feature Engineering
- REST API built with FastAPI
- Automatic Input Validation using Pydantic
- Prediction History stored in PostgreSQL
- Dockerized Application
- Docker Compose orchestration
- Interactive API Documentation (Swagger UI)
- Modular and production-ready project structure

---

## 🏗️ System Architecture

## 🏗️ System Architecture

<p align="center">
  <img src="assets/workflow_dig.png" alt="System Architecture" width="900">
</p>

```
                  Client
                     │
                     ▼
             FastAPI REST API
                     │
             Pydantic Validation
                     │
                     ▼
           Feature Scaling (Scaler)
                     │
                     ▼
           K-Means Clustering Model
                     │
          ┌──────────┴──────────┐
          ▼                     ▼
   Prediction Response     PostgreSQL
                            Database
                                │
                                ▼
                     Prediction History
```

---

## 🛠️ Tech Stack

| Category | Technology |
|----------|------------|
| Programming Language | Python 3.11 |
| Machine Learning | Scikit-Learn |
| Data Processing | Pandas, NumPy |
| API Framework | FastAPI |
| Validation | Pydantic |
| Database | PostgreSQL |
| Containerization | Docker |
| Orchestration | Docker Compose |
| Model Serialization | Joblib |

---

## 📂 Project Structure

```
Customer-Intelligence-Platform
│
├── api/
│   └── main.py
│
├── src/
│   ├── config.py
│   ├── database.py
│   ├── predict.py
│   ├── preprocessing.py
│   └── train.py
│
├── models/
│   ├── kmeans_model.pkl
│   └── scaler.pkl
│
├── initdb/
│   └── init.sql
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## 🤖 Machine Learning Pipeline

1. Data Cleaning
   - Missing value handling
   - Invalid age removal
   - Data preprocessing

2. Exploratory Data Analysis
   - Distribution analysis
   - Outlier detection
   - Feature relationships

3. Feature Engineering
   - Age
   - Income
   - Total Spending
   - Total Purchases
   - Children

4. Feature Scaling
   - StandardScaler

5. Customer Segmentation
   - K-Means Clustering

6. Model Serialization
   - Joblib

7. Deployment
   - FastAPI
   - PostgreSQL
   - Docker
   - Docker Compose

---

## 🚀 Getting Started

### Clone the Repository

```bash
git clone https://github.com/Onkar0153-ok/customer-Intelligence-machine_learning_project.git

cd Customer-Intelligence-Platform
```

---

### Configure Environment Variables

Create a `.env` file in the project root.

```env
DB_HOST=postgres
DB_NAME=postgres
DB_USER=postgres
DB_PASSWORD=your_password
DB_PORT=5432
```

---

### Run with Docker Compose

```bash
docker compose up --build
```

---
## 📸 API Documentation

The project provides interactive API documentation using Swagger UI.

### Swagger Home

<p align="center">
  <img src="assets/swagger1.png" width="900">
</p>

### Prediction Endpoint

<p align="center">
  <img src="assets/swagger2.png" width="900">
</p>


### API Documentation

After the containers start successfully, open:

```
http://localhost:8000/docs
```

---

## 📡 API Example

### Endpoint

```
POST /predict
```

### Request

```json
{
    "Age": 35,
    "Income": 50000,
    "total_spending": 1200,
    "Total_purchases": 20,
    "Children": 1
}
```

### Response

```json
{
    "cluster": 2,
    "segment": "Loyal High-Value Customers"
}
```

---

## 📸 API Documentation

The project provides interactive API documentation using Swagger UI.

### Swagger Home

<p align="center">
  <img src="assets/swagger-home.png" width="900">
</p>

### Prediction Endpoint

<p align="center">
  <img src="assets/swagger-predict.png" width="900">
</p>

## 📈 Business Value

Customer segmentation enables businesses to:

- Identify high-value customers
- Personalize marketing campaigns
- Improve customer retention
- Optimize promotional strategies
- Increase customer lifetime value

---

## 🔮 Future Improvements

- Authentication & Authorization
- Batch CSV Predictions
- Interactive Dashboard
- MLflow Integration
- CI/CD Pipeline
- Model Monitoring
- Cloud Deployment (AWS/GCP/Azure)
- Kubernetes Deployment

---

## 📚 Key Learnings

This project demonstrates the complete workflow of building and deploying a machine learning solution, including:

- Data preprocessing and feature engineering
- Unsupervised Machine Learning using K-Means
- REST API development with FastAPI
- PostgreSQL database integration
- Docker containerization
- Docker Compose orchestration
- Environment variable management
- Production-oriented project organization

---

## 👨‍💻 Author

**Onkar Shankar Kurhade**

Computer Engineering Student | Aspiring Machine Learning Engineer

- GitHub: https://github.com/<your-username>
- LinkedIn: https://linkedin.com/in/<your-profile>

---

⭐ If you found this project useful, consider giving it a star.