# Credit Card Fraud Detection System

## Overview

The Credit Card Fraud Detection System is a machine learning-based web application that predicts whether a credit card transaction is fraudulent or legitimate. The project uses a trained classification model and provides an interactive user interface built with Streamlit for real-time predictions.

This project was developed to gain hands-on experience in machine learning workflows, model deployment, and web application development using Python.

---

## Features

* Predicts whether a transaction is fraudulent or legitimate
* Interactive web interface built with Streamlit
* Accepts transaction details as user input
* Displays prediction results instantly
* Shows fraud probability score (if supported by the model)
* Uses a trained machine learning model saved with Joblib

---

## Dataset

The model was trained using the Credit Card Fraud Detection dataset from Kaggle.

Dataset characteristics:

* Transaction Time
* Transaction Amount
* 28 anonymized PCA-transformed features (V1–V28)
* Target variable:

  * 0 = Legitimate Transaction
  * 1 = Fraudulent Transaction

The PCA-transformed features help protect sensitive customer information while preserving patterns useful for fraud detection.

---

## Technologies Used

* Python
* Streamlit
* Pandas
* NumPy
* Scikit-learn
* XGBoost
* Joblib

---

## Project Workflow

1. Load and preprocess the dataset.
2. Train a machine learning classification model.
3. Save the trained model using Joblib.
4. Build a Streamlit user interface.
5. Collect transaction details from the user.
6. Pass the input data to the trained model.
7. Display fraud prediction results and confidence scores.

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/credit-card-fraud-detection.git
cd credit-card-fraud-detection
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
streamlit run app.py
```

---

## Project Structure

```text
credit-card-fraud-detection/
│
├── app.py
├── fraud_detection_model.pkl
├── requirements.txt
├── dataset/
├── notebooks/
└── README.md
```

---

## Future Improvements

* Connect to a database for transaction storage
* Add model performance visualizations
* Support batch transaction predictions
* Deploy the application to a cloud platform
* Improve fraud detection accuracy through hyperparameter tuning
* Integrate real-time transaction processing

---

## Learning Outcomes

Through this project, I gained practical experience in:

* Data preprocessing and analysis
* Machine learning model development
* Model serialization using Joblib
* Building interactive applications with Streamlit
* Deploying machine learning solutions in a user-friendly interface

---

## Disclaimer

This project is developed for educational and learning purposes. It should not be used as a production-grade fraud detection system without additional security, validation, and large-scale testing.
