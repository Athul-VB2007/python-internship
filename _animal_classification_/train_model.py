
import os
import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.callbacks import EarlyStopping

# DATASET PATHS
TRAIN_DIR = r"C:\PYTHON\animal classification\animals_dataset\train"
VALIDATION_DIR = r"C:\PYTHON\animal classification\animals_dataset\validation"
TEST_DIR = r"C:\PYTHON\animal classification\animals_dataset\test"

# SETTINGS
IMAGE_SIZE = (128, 128)
BATCH_SIZE = 32
EPOCHS = 15

# LOAD TRAINING DATA
train_datagen = ImageDataGenerator(rescale=1.0 / 255)

train_data = train_datagen.flow_from_directory(
    TRAIN_DIR,
    target_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    class_mode="categorical"
)

# LOAD VALIDATION DATA
validation_datagen = ImageDataGenerator(rescale=1.0 / 255)

validation_data = validation_datagen.flow_from_directory(
    VALIDATION_DIR,
    target_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    class_mode="categorical"
)

# LOAD TEST DATA
test_data = validation_datagen.flow_from_directory(
    TEST_DIR,
    target_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    shuffle=False
)

# DISPLAY CLASS NAMES
print("ANIMAL CLASSES:", train_data.class_indices)

# BUILD CNN MODEL
model = models.Sequential([
    layers.Input(shape=(128, 128, 3)),

    layers.Conv2D(32, (3, 3), activation="relu"),
    layers.MaxPooling2D(2, 2),

    layers.Conv2D(64, (3, 3), activation="relu"),
    layers.MaxPooling2D(2, 2),

    layers.Conv2D(128, (3, 3), activation="relu"),
    layers.MaxPooling2D(2, 2),

    layers.Flatten(),
    layers.Dense(128, activation="relu"),
    layers.Dropout(0.5),
    layers.Dense(5, activation="softmax")
])

# COMPILE MODEL
model.compile(
    optimizer="adam",
    loss="categorical_crossentropy",
    metrics=["accuracy"]
)

# DISPLAY MODEL
model.summary()

# EARLY STOPPING
early_stop = EarlyStopping(
    monitor="val_loss",
    patience=3,
    restore_best_weights=True
)

# TRAIN MODEL
history = model.fit(
    train_data,
    validation_data=validation_data,
    epochs=EPOCHS,
    callbacks=[early_stop]
)

# TEST MODEL
test_loss, test_accuracy = model.evaluate(test_data)

print("TEST ACCURACY:", test_accuracy * 100, "%")

# SAVE MODEL
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "models")

os.makedirs(MODEL_DIR, exist_ok=True)

MODEL_PATH = os.path.join(MODEL_DIR, "animal_model.keras")

model.save(MODEL_PATH)

print("MODEL SAVED SUCCESSFULLY!")
print("MODEL LOCATION:", MODEL_PATH)
