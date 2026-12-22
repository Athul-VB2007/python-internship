
import streamlit as st
import pandas as pd
import joblib
import os

# LOAD MODEL
folder = os.path.dirname(os.path.abspath(__file__))
model = joblib.load(os.path.join(folder, 'titanic_model.pkl'))

# PAGE SETTINGS
st.set_page_config(page_title="Titanic Prediction", page_icon="🚢")

# SIDEBAR
st.sidebar.title("TITANIC PROJECT")
page = st.sidebar.radio("Navigation", ["Home", "About", "Prediction"])

# HOME PAGE
if page == "Home":

    st.title("TITANIC SURVIVAL PREDICTION")

    st.write("This application predicts whether a Titanic passenger survived or not using a Decision Tree algorithm.")

    st.image("https://upload.wikimedia.org/wikipedia/commons/f/fd/RMS_Titanic_3.jpg")

    st.subheader("Machine Learning Project")

    st.write("The model is trained using the Titanic dataset.")

# ABOUT PAGE
elif page == "About":

    st.title("ABOUT THE PROJECT")

    st.write("This project uses Machine Learning to predict passenger survival on the Titanic.")

    st.write("Algorithm: Decision Tree Classifier")

    st.write("Dataset: Titanic Dataset")

    st.write("Libraries used:")
    st.write("Pandas, Scikit-learn, Streamlit and Joblib")

# PREDICTION PAGE
elif page == "Prediction":

    st.title("PASSENGER SURVIVAL PREDICTION")

    st.write("Enter passenger details below.")

    pclass = st.selectbox("Passenger Class", [1, 2, 3])

    sex = st.selectbox("Gender", ["male", "female"])

    age = st.number_input("Age", min_value=0.0, max_value=100.0, value=25.0)

    sibsp = st.number_input("Siblings / Spouses", min_value=0, max_value=10, value=0)

    parch = st.number_input("Parents / Children", min_value=0, max_value=10, value=0)

    fare = st.number_input("Ticket Fare", min_value=0.0, value=30.0)

    embarked = st.selectbox("Embarked", ["S", "C", "Q"])

    family_size = sibsp + parch + 1

    if st.button("PREDICT SURVIVAL"):

        data = pd.DataFrame([{
            'Pclass': pclass,
            'Sex': sex,
            'Age': age,
            'SibSp': sibsp,
            'Parch': parch,
            'Fare': fare,
            'Embarked': embarked,
            'FamilySize': family_size
        }])

        prediction = model.predict(data)

        if prediction[0] == 1:
            st.success("Passenger is predicted to SURVIVE!")
        else:
            st.error("Passenger is predicted NOT TO SURVIVE.")
