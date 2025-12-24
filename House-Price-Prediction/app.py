import streamlit as st
import pickle
import numpy as np

# Load model
model = pickle.load(open('model.pkl', 'rb'))

st.title("🏠 House Price Prediction App")

area = st.number_input("Area (sq ft)", 300, 10000, step=50)
bedrooms = st.slider("Bedrooms", 1, 10, 2)
bathrooms = st.slider("Bathrooms", 1, 10, 1)
airconditioning = st.selectbox("Air Conditioning", ["No", "Yes"])
stories = st.slider("Stories", 1, 4, 1)
parking = st.slider("Parking Spaces", 0, 5, 1)

ac = 1 if airconditioning == "Yes" else 0

if st.button("Predict Price"):
    input_data = np.array([[area, bedrooms, bathrooms, ac, stories, parking]])
    prediction = model.predict(input_data)
    st.success(f"Estimated Price: ₹{int(prediction[0]):,}")
    