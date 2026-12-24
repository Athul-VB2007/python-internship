
import streamlit as st
from ultralytics import YOLO
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from PIL import Image
import numpy as np

st.set_page_config(page_title="Smart Traffic Monitoring", page_icon="🚦")

# LOAD YOLO MODEL
@st.cache_resource
def load_model():
    return YOLO("yolov8n.pt")


# TRAFFIC QUESTIONS AND ANSWERS
questions = [
    "What is a red traffic light?",
    "What does a yellow traffic light mean?",
    "What does a green traffic light mean?",
    "What does a stop sign mean?",
    "What does a no entry sign mean?",
    "What is a zebra crossing?",
    "What is the speed limit?",
    "Why should we wear helmets?",
    "Why should we wear seat belts?",
    "What should we do when an ambulance comes?",
    "What is drunk driving?",
    "What is overspeeding?",
    "What is a one way road?",
    "What is a pedestrian crossing?"
]

answers = [
    "Red means STOP. Wait until the light changes.",
    "Yellow means slow down and get ready to stop if it is safe.",
    "Green means you can go if the road is clear.",
    "A stop sign means you must stop your vehicle.",
    "A no entry sign means you cannot enter that road.",
    "A zebra crossing is a place where people can cross the road.",
    "The speed limit is the maximum speed allowed on a road.",
    "Helmets protect our heads during accidents.",
    "Seat belts help protect us during accidents.",
    "Give way to the ambulance and let it pass.",
    "Drunk driving means driving after drinking alcohol. It is illegal.",
    "Overspeeding means driving faster than the allowed speed.",
    "A one way road allows vehicles to move in only one direction.",
    "A pedestrian crossing is a marked place for people to cross the road."
]

# NLP MODEL
vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(questions)


# SIDEBAR
st.sidebar.title("🚦 Smart Traffic System")

page = st.sidebar.radio(
    "Select Page",
    ["Home", "Prediction", "Chatbot"]
)


# HOME PAGE
if page == "Home":

    st.title("Smart Traffic Monitoring System")

    st.write("Welcome to the Smart Traffic Monitoring System.")

    st.write("This project uses YOLO to detect objects and NLP to answer traffic-related questions.")

    st.subheader("Main Features")

    st.write("1. Detect vehicles and other objects.")
    st.write("2. Upload images and get predictions.")
    st.write("3. Chatbot for traffic rules and road signs.")


# PREDICTION PAGE
elif page == "Prediction":

    st.title("Object Detection")

    st.write("Upload a traffic image to detect objects.")

    uploaded_file = st.file_uploader(
        "Choose an image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:

        image = Image.open(uploaded_file).convert("RGB")

        st.image(image, caption="Uploaded Image")

        if st.button("Run Prediction"):

            model = load_model()

            results = model.predict(np.array(image))

            result_image = results[0].plot()

            result_image = result_image[:, :, ::-1]

            st.subheader("Detection Result")

            st.image(result_image)

            st.write("Detected Objects:")

            names = results[0].boxes.cls.tolist()

            if names:
                for name in names:
                    st.write("-", model.names[int(name)])
            else:
                st.write("No objects detected.")


# CHATBOT PAGE
elif page == "Chatbot":

    st.title("Traffic Rules Chatbot")

    st.write("Ask questions about traffic rules, road signs and road safety.")

    user_question = st.text_input("Enter your question:")

    if st.button("Ask"):

        if user_question.strip():

            user_vector = vectorizer.transform([user_question])

            similarity = cosine_similarity(
                user_vector,
                question_vectors
            )

            best_match = similarity.argmax()

            if similarity[0][best_match] >= 0.12:

                st.success(answers[best_match])

            else:

                st.warning("Sorry, I don't know the answer. Try another traffic-related question.")

        else:

            st.warning("Please enter a question.")
