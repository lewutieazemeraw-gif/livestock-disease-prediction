import streamlit as st
import joblib
import numpy as np

# Load trained model
model = joblib.load("livestock_disease_model.pkl")

st.title("🐄 Livestock Disease Prediction System")
st.write("Enter animal details below:")

# ===============================
# USER INPUTS (FRIENDLY FORMAT)
# ===============================

animal_type = st.selectbox(
    "Animal Type",
    ["Cattle", "Sheep", "Goat", "Donkey", "Camel"]
)

age = st.number_input("Age", min_value=0)

sex = st.selectbox("Sex", ["Male", "Female"])

vaccinated = st.selectbox("Vaccinated", ["Yes", "No"])

feed_type = st.selectbox(
    "Feed Type",
    ["Hay", "Silage", "Grass", "Mixed Feed"]
)

housing = st.selectbox(
    "Housing Hygiene",
    ["Good", "Moderate", "Poor"]
)

water = st.selectbox(
    "Water Source",
    ["Tap Water", "Borehole", "Well", "River"]
)

history = st.selectbox("Disease History", ["Yes", "No"])

# ===============================
# ENCODING MAPPING
# ===============================

animal_map = {
    "Cattle": 0,
    "Sheep": 1,
    "Goat": 2,
    "Donkey": 3,
    "Camel": 4
}

sex_map = {
    "Male": 0,
    "Female": 1
}

yes_no_map = {
    "No": 0,
    "Yes": 1
}

feed_map = {
    "Hay": 0,
    "Silage": 1,
    "Grass": 2,
    "Mixed Feed": 3
}

housing_map = {
    "Good": 2,
    "Moderate": 1,
    "Poor": 0
}

water_map = {
    "Tap Water": 0,
    "Borehole": 1,
    "Well": 2,
    "River": 3
}

# ===============================
# CONVERT INPUTS TO NUMBERS
# ===============================

animal_type = animal_map[animal_type]
sex = sex_map[sex]
vaccinated = yes_no_map[vaccinated]
feed_type = feed_map[feed_type]
housing = housing_map[housing]
water = water_map[water]
history = yes_no_map[history]

# ===============================
# PREDICTION
# ===============================

if st.button("Predict Disease Status"):

    input_data = np.array([[
        animal_type,
        age,
        sex,
        vaccinated,
        feed_type,
        housing,
        water,
        history
    ]])

    prediction = model.predict(input_data)

    # Output result
    if prediction[0] == 1:
        st.error("⚠️ Disease Detected in Animal")
    else:
        st.success("✅ Animal is Healthy")