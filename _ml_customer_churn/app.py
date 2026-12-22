
import streamlit as st
import pandas as pd
import joblib

#LOAD MODEL
model = joblib.load("churn_model.pkl")
columns = joblib.load("columns.pkl")

#PAGE SETTINGS
st.set_page_config(page_title="Customer Churn Prediction")

#SIDEBAR
st.sidebar.title("CUSTOMER CHURN")
page = st.sidebar.radio("MENU", ["Home", "About", "Prediction"])

#HOME PAGE
if page == "Home":
    st.title("CUSTOMER CHURN PREDICTION")
    st.write("This application predicts whether a telecom customer may leave the company.")
    st.image("https://images.unsplash.com/photo-1557200134-90327ee9fafa?w=1000")
    st.subheader("Machine Learning Project")

#ABOUT PAGE
elif page == "About":
    st.title("ABOUT THE PROJECT")
    st.write("Customer churn means a customer stops using a company's service.")
    st.write("This project uses machine learning to predict customer churn.")
    st.write("Dataset: Telecom Customer Churn Dataset")
    st.write("Algorithms: Logistic Regression and Random Forest")
    st.write("Libraries: Pandas, Matplotlib, Seaborn, Scikit-learn and Streamlit")

#PREDICTION PAGE
elif page == "Prediction":
    st.title("CUSTOMER CHURN PREDICTION")

    gender = st.selectbox("Gender", ["Female", "Male"])
    senior = st.selectbox("Senior Citizen", [0, 1])
    partner = st.selectbox("Partner", ["Yes", "No"])
    internet = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
    contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])

    monthly = st.number_input("Monthly Charges", min_value=0.0, value=70.0)
    total = st.number_input("Total Charges", min_value=0.0, value=840.0)

    if st.button("PREDICT"):

        data = pd.DataFrame([{
            "gender": gender,
            "SeniorCitizen": senior,
            "Partner": partner,
            "InternetService": internet,
            "Contract": contract,
            "MonthlyCharges": monthly,
            "TotalCharges": total,
            "Dependents": "No",
            "PhoneService": "Yes",
            "MultipleLines": "No",
            "OnlineSecurity": "No",
            "OnlineBackup": "No",
            "DeviceProtection": "No",
            "TechSupport": "No",
            "StreamingTV": "No",
            "StreamingMovies": "No",
            "PaperlessBilling": "Yes",
            "PaymentMethod": "Electronic check"
        }])

        data = pd.get_dummies(data)
        data = data.reindex(columns=columns, fill_value=0)

        prediction = model.predict(data)

        if prediction[0] == 1:
            st.error("Customer may leave the company.")
        else:
            st.success("Customer is likely to stay.")

