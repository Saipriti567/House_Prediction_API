# House Price Prediction API

A Machine Learning-powered REST API built using FastAPI that predicts house prices based on housing-related features.

## Overview

This project integrates Machine Learning with FastAPI to provide house price predictions through RESTful API endpoints. Users can make predictions for a single house or upload a CSV file for batch predictions.

## Features

* House price prediction using a trained Machine Learning model
* FastAPI-based REST API
* Input validation using Pydantic
* Batch prediction through CSV upload
* Download prediction results as CSV
* Interactive Swagger API documentation
* Clean and modular project structure

## Tech Stack

* Python
* FastAPI
* Pandas
* Scikit-Learn
* Joblib
* Pydantic
* Uvicorn

## Project Structure

```text
House_Prediction_API/
│
├── main.py
├── train.py
├── explore.py
├── requirements.txt
├── test_houses.csv
├── .gitignore
└── README.md
```

> Note: Trained model files are excluded from the repository due to GitHub file size limitations.

## API Endpoints

### Home Endpoint

**GET /**

Returns a welcome message indicating that the API is running successfully.

---

### Predict House Price

**POST /predict**

Predicts the price of a single house using the provided features.

#### Example Request

```json
{
  "MedInc": 8.3252,
  "HouseAge": 41.0,
  "AveRooms": 6.984,
  "AveBedrms": 1.023,
  "Population": 322.0,
  "AveOccup": 2.555,
  "Latitude": 37.88,
  "Longitude": -122.23
}
```

---

### Batch Prediction

**POST /predict-csv**

Upload a CSV file containing multiple records and receive predictions for all rows.

## Installation

### Clone Repository

```bash
git clone https://github.com/Saipriti567/House_Prediction_API.git
cd House_Prediction_API
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the API

```bash
uvicorn main:app --reload
```

## API Documentation

After starting the server, open:

```text
http://127.0.0.1:8000/docs
```

FastAPI automatically generates interactive Swagger documentation where you can test all endpoints.

## Machine Learning Workflow

1. Data Exploration
2. Data Preprocessing
3. Feature Selection
4. Model Training
5. Model Serialization using Joblib
6. API Integration with FastAPI
7. Prediction Serving

## Future Enhancements

* JWT Authentication
* Docker Containerization
* Database Integration
* Cloud Deployment
* Logging and Monitoring
* Model Versioning

## Learning Outcomes

Through this project, I gained hands-on experience with:

* FastAPI development
* REST API design
* Pydantic validation
* Machine Learning model integration
* File handling in APIs
* CSV-based batch predictions
* Git and GitHub workflow


