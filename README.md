🚗 Used Car Price Comparison System
Cars24 vs CarDekho (Machine Learning Project)
📌 Project Overview
This project is a machine learning–based web application that compares used car prices between Cars24 and CarDekho platforms.
It uses Random Forest Regression models trained separately on Cars24 and CarDekho datasets to predict and compare resale prices based on user-selected car features.
The application is built using Streamlit for an interactive UI.

🎯 Problem Statement
Used car prices vary significantly across platforms like Cars24 and CarDekho due to different pricing strategies and seller factors.
This project aims to:
Predict used car prices for both platforms
Compare prices side-by-side
Highlight price differences for better decision-making

🧠 Machine Learning Approach
Algorithm Used: Random Forest Regressor
Why Random Forest?
Handles non-linear relationships
Works well with categorical + numerical features
Reduces overfitting using ensemble learning
Two separate models are trained:
cars24_model.pkl
cardekho_model.pkl

📊 Features Used
Cars24 Model Features
Car Name
Manufacturing Year
Kilometers Driven
Fuel Type
Transmission
Car Type (Hatchback / Sedan / SUV)
CarDekho Model Features
Car Name
Manufacturing Year
Kilometers Driven
Fuel Type
Seller Type (Individual / Dealer)
Transmission
Owner Type (First / Second / Third Owner)

🛠️ Tech Stack
Python
Pandas
Scikit-learn
Streamlit
Pickle
OS module
