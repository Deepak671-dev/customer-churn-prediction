import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("model/churn_model.pkl")

st.title("Customer Churn Prediction")

st.write("Enter customer details")

# Numeric Inputs
tenure = st.number_input("Tenure (months)", min_value=0)
monthly = st.number_input("Monthly Charges", min_value=0.0)
total = st.number_input("Total Charges", min_value=0.0)

# Categorical Inputs
gender = st.selectbox("Gender", ["Male", "Female"])
partner = st.selectbox("Partner", ["Yes", "No"])
dependents = st.selectbox("Dependents", ["Yes", "No"])
contract = st.selectbox("Contract Type", ["Month-to-month", "One year", "Two year"])
internet = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
paperless = st.selectbox("Paperless Billing", ["Yes", "No"])
payment = st.selectbox(
    "Payment Method",
    ["Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"]
)

if st.button("Predict Churn"):

    # Create dataframe with training columns
    new_data = pd.DataFrame(0, index=[0], columns=model.feature_names_in_)

    # Fill numeric features
    new_data["tenure"] = tenure
    new_data["MonthlyCharges"] = monthly
    new_data["TotalCharges"] = total

    # Encode categorical variables
    if gender == "Male":
        new_data["gender_Male"] = 1

    if partner == "Yes":
        new_data["Partner_Yes"] = 1

    if dependents == "Yes":
        new_data["Dependents_Yes"] = 1

    if contract == "One year":
        new_data["Contract_One year"] = 1
    elif contract == "Two year":
        new_data["Contract_Two year"] = 1

    if internet == "Fiber optic":
        new_data["InternetService_Fiber optic"] = 1
    elif internet == "No":
        new_data["InternetService_No"] = 1

    if paperless == "Yes":
        new_data["PaperlessBilling_Yes"] = 1

    if payment == "Electronic check":
        new_data["PaymentMethod_Electronic check"] = 1
    elif payment == "Mailed check":
        new_data["PaymentMethod_Mailed check"] = 1
    elif payment == "Credit card (automatic)":
        new_data["PaymentMethod_Credit card (automatic)"] = 1

    # Predict
    prediction = model.predict(new_data)
    probability = model.predict_proba(new_data)[0][1]

    # Display result
    if prediction[0] == 1:
        st.error(f"Customer likely to churn (Probability: {probability:.2f})")
    else:
        st.success(f"Customer likely to stay (Probability: {1-probability:.2f})")
