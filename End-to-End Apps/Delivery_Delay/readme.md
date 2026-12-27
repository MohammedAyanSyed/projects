![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
[![Pydantic](https://img.shields.io/badge/Pydantic-Data_Validation-E92063?logo=pydantic)](https://docs.pydantic.dev/)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green?logo=fastapi)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red?logo=streamlit)
![Docker](https://img.shields.io/badge/Docker-Containerized-blue?logo=docker)
![Render](https://img.shields.io/badge/Render-Deployed-purple?logo=render)
![Optuna](https://img.shields.io/badge/Optuna-Hyperparameter%20Tuning-orange)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-f7931e?logo=scikitlearn)
![XGBoost](https://img.shields.io/badge/XGBoost-ML-189dcc?logo=xgboost)
[![LightGBM](https://img.shields.io/badge/LightGBM-ML-9ACD32?logo=lightgbm)](https://lightgbm.readthedocs.io/)
[![Stacking](https://img.shields.io/badge/Stacking-Ensemble_Learning-6A5ACD?logo=python)](https://scikit-learn.org/stable/modules/ensemble.html#stacked-generalization)

# 🚛 Late Delivery Prediction

A machine learning that predicts late delivery risk using passed delivery data.This project has complete data science and deployment lifecycle, from data collection and preprocessing to API deployment and interactive web application development.

## 📌 Overview

The Late Delivery Risk Prediction project is an end-to-end machine learning application designed to predict the likelihood of delivery delays using historical delivery data. It aims to identify potential late deliveries in advance, helping businesses improve logistics planning, optimize delivery operations, and enhance customer satisfaction.

## 🔄 Project Workflow

---

### 💾 Data Collection
- Gathered publicly available delivery delay datasets.
- dataset for analysis and modeling.

### 🧹 Data Cleaning & Preprocessing
- Handled missing values and duplicates.
- Processed categorical and numerical features.
- Performed feature engineering to create meaningful predictors.

### 📊 Exploratory Data Analysis (EDA)
- Analyzed delivery patterns and late delivery trends.
- Identified relationships between features and late delivery riskdd.
- Visualized key insights using charts and statistical summaries.

### ⚙️ Feature Engineering
- Extracted date and time-based features.
- Created additional features to improve model performance.
- Ex: Order Hour ,Weekend etc

### ⌛ Preprocessing
- Applied appropriate frequency encoding on categorical columns
- Applied appropriate scaling on numerical columns

### 🦾 Model Development
- Trained and evaluated multiple machine learning models.
- Compared model performance using relevant evaluation metrics.
- Developed a Stacking Ensemble model to combine predictions from multiple base learners.
- Trained a meta-model (meta-learner) to generate final predictions from the base models' outputs.
- Selected the best-performing model/ensemble for deployment.

### 💁‍♂️ API Development
- Built a API using FastAPI.
- Developed a prediction API endpoint to predict late delivery risk based on user-provided order parameters

### 🧊 Containerization
- Dockerized the FastAPI application.
- Ensuring consistent deployment across environments.

### 🚀 Deployment
- Deployed the Dockerized FastAPI service on Render.
- Connected the deployed API to the frontend application.

### 📱 Streamlit Application
- Developed an interactive Streamlit dashboard.
- Allows users to input product order details and receive real-time predictions on whether the delivery is likely to be delayed or delivered on time.

---

## 🛠️ Tech Stack
- Data Science
  - Python
  - Numpy 
  - Pandas
  - Matplotlib
  - Seaborn
  - Plotly
  - Scipy
  - Graphviz
  - Scikit-Learn
  - LightGBM
  - XGBoost
  - Optuna
- Backend
    - PostgreSQl
    - FastAPI
    - Uvicorn
    - Pydantic
- Deployment
  - Docker & Docker Hub
  - Render
- Frontend
  - Streamlit 

--- 
## 📊 Machine Learning Workflow
### Data Preparation
- Handled missing values and duplicates
- Processed categorical and numerical features
### Feature Engineering
- Date and time feature extraction
- Frequency Encoding categorical variables
- Scaling numerical features 

### Base Model Training

 - Trained and evaluated multiple machine learning algorithms, including:
   - LightGBM
   - LinearSVC
   - XGBoost
 - Hyperparameter Optimization
   - Used Optuna for automated hyperparameter tuning.
   - Optimized individual base models to achieve better predictive performance.
 - Stacking Ensemble Classifier
   - Combined multiple base learners using a Stacking Classifier.
   - Trained a Logistic Regression meta-model (meta-learner) to learn from the base models' predictions.
   - Evaluated the ensemble against individual models using relevant classification metrics.
   - Selected the best-performing Stacking Classifier for deployment.
 
## 🚀 Live Deployments
- 📝 Colab Notebook : [Colab](https://colab.research.google.com/drive/1n3WYkRfOGKGDLRpMelsxDZLq5cfYGUIb)
- 🐋 Docker Hub : [Docker Image](https://hub.docker.com/repository/docker/ayansyed19/delivery-delay-api/general)
- ⚡ Render : [API](https://delivery-delay-api-latest.onrender.com/docs)
- 🧩 Streamlit Application : [APP](https://delivery-delay-pred.streamlit.app/)

---

## 📁 File Structure
```text
Delivery_Delay_Risk/
|
├── app/
|    ├── HOME.py
|    ├── Dashboard.py
|    ├── Prediction.py
|    ├── Project_Workflow.py
|    ├── API.py
|    └──__init__.py
│
├── artifacts/
|    ├── meta_model.pkl
|    ├── frequency_encoder.pkl
|    ├── Scaler.pkl 
|    └── best_params.pkl
│
├── data/
|    ├── processed/
|    |   ├── scores.csv
|    |   ├── feature_importance.csv
|    |   ├── FE.csv
|    |   └── Cleaned.csv
|    └── raw/
|        └── SupplyChain.csv
│
├── images/
|     ├── cover_image.png
|     ├── libraries_used.png
|     ├── ml_model_used.png
|     └──dashboard_images.png
│
├── notebooks/
|    ├── Delivery_EDA.ipynb
|    └── hypothesis_testing.ipynb
|
├── screenshots/
|    ├── Prediction.png
|    ├── Workflow.png
|    └── Homepage.png
|
├── src/
|    └── delivery_delay_analysis.sql
|
├── src/
|    ├── data_processing
|    |    ├── Feature_Selection.py
|    |    ├── Feature_Engineering.csv 
|    |    └── Data_Cleaning.py
|    └── model_building
|         ├── Final_model.py
|         ├── Hyperparameter_tuning.py
|         ├── Preprocessing.py
|         └── __init__.py
| 
├── readme.md
| 
├── requirements.txt
| 
└──  Dockerfile
```

## 📸 Screenshots
### Home Page
![Home.png](screenshots/Homepage.png)

![Home2.png](screenshots/Homepage-2.png)

### Workflow Page
![Workflow.png](screenshots/Workflow.png)

![Workflow.png](screenshots/Workflow-2.png)

### Prediction Page
![Prediction.png](screenshots/Prediction.png)

### API Docs
![API.png](screenshots/API_docs.png)

## ‍💻 Author
Built by **Mohammed Ayan Syed** Aspiring Applied AI Engineer
- GitHub: [Username](https://github.com/MohammedAyanSyed)
- LinkedIn: [Profile](https://www.linkedin.com/in/mohammed-ayan-syed)
- Email: [Email Id](ayansyed191919@gmail.com)