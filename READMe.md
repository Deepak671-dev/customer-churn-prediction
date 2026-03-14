# Customer Churn Prediction 

# Project Overview
This project whether a telecom customer will leave the company (churn) or stay using machine learning.

Customer churn prediction helps companies identify customer who are likely to leave so they can take preventive actions.

---

## Dataset 
Dataset used: Telco customer churn Dataset

Features include:
- Tenure
- Monthly Charges
- Total Charges
- Contract Type
- Internet Service
- Payment Method
- Many customer service features

Target Variable
- **Churn (Yes/No)**

---

## Technologies Used
- Python
- pandas
- scikit-learn
- XGBoost
- Streamlit
- Matplotlib
- Seaborn

Libraries used:
- pandas
- scikit-learn
- xgboost
- streamlit
- joblit

---

## Models Used
- Logistic Regression
- Random Forest
- XGBoost (Best Performing Model)

---

## Model Deployment
The model is deployed using **Streamlit** to create a web interface where user can input customer information and predict churn.

Run the app locally:
streamlit run app.py


## Example Values Likely to Predict Churn (Customer Will Leave)

Case 1 (Very High Churn Probability)
Tenure:1
Monthly Charges: 100
Total Charges: 100
Gender: Male
Partner: No
Dependents: No
Contract: Month-to-Month
Internet Services: Fiber optic
Paperless Billing: Yes
Payment Method : Electronic check

Case 2 (Another High Churn Case)
Tenure:2
Monthly Charges: 95
Total Charges: 195
Gender: Female
Partner: No
Dependents: No
Contract: Month-to-Month
Internet Services: Fiber optic
Paperless Billing: Yes
Payment Method : Electronic check


## Example Values for Customer Stay
just for comparison:

Tenure:50
Monthly Charges: 60
Total Charges: 3000
Gender: Male
Partner: Yes
Dependents: Yes
Contract: Two year
Internet Services: DSL
Paperless Billing: No
Payment Method : Credit card (automatic)


---

## Results
The XGBoost model achieved strong performance in predicting customer churn and identifying key factors influencing churn.

---

## Future Improvements
- Add more advanced feature engineering
- Improve UI design
- Deploy the application online

