# 🏠 House Price Prediction App

This is a simple **Machine Learning + Streamlit** web application that predicts house prices based on user inputs such as area, number of bedrooms, bathrooms, air conditioning, stories, and parking spaces.

---

## 📁 Project Structure

project_folder/
│
├── app.py          # Streamlit web app
├── train.py        # Model training script
├── Housing.csv     # Dataset
├── model.pkl       # Trained ML model
├── requirements.txt# Required Python libraries
└── README.md       # Project documentation


---

## 📊 Dataset

The dataset contains house-related features such as:
- Area (sq ft)
- Bedrooms
- Bathrooms
- Stories
- Parking
- Air Conditioning
- Price (target variable)

---

## 🤖 Machine Learning Model

- Algorithm: **Linear Regression**
- Library: **scikit-learn**
- Target: `price`
- Selected Features:
  - `area`
  - `bedrooms`
  - `bathrooms`
  - `airconditioning`
  - `stories`
  - `parking`

The trained model is saved as `model.pkl`.

