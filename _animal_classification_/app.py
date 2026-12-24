
import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image
import os

# PAGE SETTINGS
st.set_page_config(page_title="Animal Classifier", page_icon="🐾")

# TITLE
st.title("🐾 ANIMAL CLASSIFICATION")
st.write("Upload an image to identify the animal.")

# LOAD TRAINED MODEL
@st.cache_resource
def load_model():
    model_path = os.path.join("models", "animal_model.keras")
    return tf.keras.models.load_model(model_path)

# UPLOAD IMAGE
uploaded_file = st.file_uploader(
    "Upload an animal image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    # DISPLAY IMAGE
    image = Image.open(uploaded_file).convert("RGB")
    st.image(image, caption="Uploaded Image", width=350)

    # CLASSIFY BUTTON
    if st.button("CLASSIFY ANIMAL"):

        model = load_model()

        # PREPROCESS IMAGE
        resized_image = image.resize((128, 128))
        image_array = np.array(resized_image) / 255.0
        image_array = np.expand_dims(image_array, axis=0)

        # PREDICT ANIMAL
        prediction = model.predict(image_array)

        # ANIMAL CLASSES
        animals = ["cat", "cow", "deer", "dog", "lion"]

        predicted_index = np.argmax(prediction[0])
        predicted_animal = animals[predicted_index]
        confidence = float(prediction[0][predicted_index]) * 100

        # DISPLAY RESULT
        st.success("PREDICTION COMPLETE!")
        st.subheader("Predicted Animal: " + predicted_animal.upper())
        st.write(f"Confidence: {confidence:.2f}%")
