import streamlit as st
from sklearn.linear_model import LinearRegression
import numpy as np

# Training Data
X = np.array([
    [1000, 2, 5],
    [1200, 3, 4],
    [1500, 4, 2],
    [1800, 5, 1],
    [2000, 6, 1]
])

# Prices
y = np.array([50, 60, 80, 95, 110])

# Train Model
model = LinearRegression()
model.fit(X, y)

# Title
st.title("House Price Prediction App")

# User Inputs
area = st.number_input("Enter Area")

bedrooms = st.number_input("Enter Bedrooms")

age = st.number_input("Enter House Age")

# Predict Button
if st.button("Predict Price"):

    prediction = model.predict([[area, bedrooms, age]])

    st.success(f"Predicted Price: {prediction[0]:.2f} Lakhs")