import streamlit as st
import pickle
import pandas as pd

# Load Model
with open(
    'penguin_model.pkl',
    'rb'
) as file:

    model = pickle.load(file)

# Page Title
st.title("Penguin Species Predictor")
st.write(
    "Predict penguin species based on physical measurements."
)

# Inputs
culmen_length_mm = st.number_input(
    "Culmen Length (mm)",
    min_value=30.0,
    max_value=65.0,
    value=45.0
)

culmen_depth_mm = st.number_input(
    "Culmen Depth (mm)",
    min_value=10.0,
    max_value=25.0,
    value=17.0
)

flipper_length_mm = st.number_input(
    "Flipper Length (mm)",
    min_value=150.0,
    max_value=250.0,
    value=200.0
)

body_mass_g = st.number_input(
    "Body Mass (g)",
    min_value=2500.0,
    max_value=7000.0,
    value=4000.0
)

island = st.selectbox(
    "Island",
    ["Biscoe", "Dream", "Torgersen"]
)

sex = st.selectbox(
    "Sex",
    ["FEMALE", "MALE"]
)

# Convert Inputs
island_Dream = 1 if island == "Dream" else 0

island_Torgersen = 1 if island == "Torgersen" else 0

sex_MALE = 1 if sex == "MALE" else 0

# Prediction

if st.button("Predict"):

    input_data = pd.DataFrame({
        'culmen_length_mm':[culmen_length_mm],
        'culmen_depth_mm':[culmen_depth_mm],
        'flipper_length_mm':[flipper_length_mm],
        'body_mass_g':[body_mass_g],
        'island_Dream':[island_Dream],
        'island_Torgersen':[island_Torgersen],
        'sex_MALE':[sex_MALE]
    })

    prediction = model.predict(
        input_data
    )[0]

    species_map = {
        0:"Adelie",
        1:"Chinstrap",
        2:"Gentoo"
    }

    st.success(
        f"Predicted Species: {species_map[prediction]}"
    )