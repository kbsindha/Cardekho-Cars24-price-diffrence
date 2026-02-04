import os
import pickle
import pandas as pd
import streamlit as st

# ======================================================
# BASIC STREAMLIT SETUP
# ======================================================
st.set_page_config(page_title="Used Car Price Comparison", layout="centered")
st.title("Used Car Price Comparison System")
st.write("Compare **Cars24** and **CarDekho** prices")


# ======================================================
# PATH HANDLING (FINAL & SAFE)
# ======================================================
APP_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.abspath(os.path.join(APP_DIR, ".."))
DATA_DIR = os.path.join(PROJECT_DIR, "data")

# ======================================================
# LOAD TRAINED MODELS
# ======================================================
cars24_model_path = os.path.join(APP_DIR, "cars24_model.pkl")
cardekho_model_path = os.path.join(APP_DIR, "cardekho_model.pkl")

cars24_model = pickle.load(open(cars24_model_path, "rb"))
cardekho_model = pickle.load(open(cardekho_model_path, "rb"))

# ======================================================
# LOAD DATASETS (FOR DROPDOWNS / SLIDERS)
# ======================================================
cars24_csv_path = os.path.join(DATA_DIR, "cars24.csv")
cardekho_csv_path = os.path.join(DATA_DIR, "car_dekho.csv")

cars24_df = pd.read_csv(cars24_csv_path)
cardekho_df = pd.read_csv(cardekho_csv_path)

# ======================================================
# PREPARE COMMON CAR LIST
# ======================================================
# Use Cars24 dataset for dropdown (to avoid empty intersection)
cars24_names = sorted(cars24_df["Car Name"].dropna().unique())
common_cars = cars24_names


# ======================================================
# PREPARE YEAR & KM RANGE FROM DATA
# ======================================================
min_year = int(min(cars24_df["Year"].min(), cardekho_df["year"].min()))
max_year = int(max(cars24_df["Year"].max(), cardekho_df["year"].max()))

min_km = int(min(cars24_df["Distance"].min(), cardekho_df["km_driven"].min()))
max_km = int(max(cars24_df["Distance"].max(), cardekho_df["km_driven"].max()))

# ======================================================
# USER INPUT SECTION
# ======================================================

st.header("Select Car Details")

car_name = st.selectbox("Select Car Model", common_cars)

year = st.slider(
    "Manufacturing Year",
    min_value=min_year,
    max_value=max_year,
    value=max_year - 3
)

km_driven = st.slider(
    "Kilometers Driven",
    min_value=min_km,
    max_value=max_km,
    value=40000,
    step=1000
)

fuel = st.selectbox("Fuel Type", ["PETROL", "DIESEL", "CNG"])

transmission = st.selectbox("Transmission", ["Manual", "Automatic"])

car_type = st.selectbox(
    "Car Type (Cars24)",
    ["HatchBack", "Sedan", "SUV"]
)

seller_type = st.selectbox(
    "Seller Type (CarDekho)",
    ["Individual", "Dealer"]
)

owner = st.selectbox(
    "Owner (CarDekho)",
    ["First Owner", "Second Owner", "Third Owner"]
)

# ======================================================
# PRICE COMPARISON
# ======================================================
if st.button("Compare Prices"):

    cars24_input = pd.DataFrame([[
        car_name, year, km_driven, fuel, transmission, car_type
    ]], columns=[
        "car_name", "year", "km_driven", "fuel", "transmission", "car_type"
    ])

    cardekho_input = pd.DataFrame([[
        car_name, year, km_driven, fuel.title(),
        seller_type, transmission, owner
    ]], columns=[
        "name", "year", "km_driven", "fuel",
        "seller_type", "transmission", "owner"
    ])

    price_cars24 = cars24_model.predict(cars24_input)[0]
    price_cardekho = cardekho_model.predict(cardekho_input)[0]

    st.subheader("Price Comparison Result")

    col1, col2 = st.columns(2)

    with col1:
        st.success(f"Cars24 Price\n₹ {int(price_cars24):,}")

    with col2:
        st.success(f"CarDekho Price\n₹ {int(price_cardekho):,}")

    diff = abs(int(price_cars24 - price_cardekho))
    st.info(f"Price Difference: ₹ {diff:,}")

# ======================================================
# FOOTER
# ======================================================
st.markdown("---")
st.caption("Cars24 vs CarDekho Price Comparison")
