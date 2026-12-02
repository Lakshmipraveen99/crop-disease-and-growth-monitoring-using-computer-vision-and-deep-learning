import tensorflow as tf
import numpy as np
import cv2

model = tf.keras.models.load_model(
    "models/crop_disease_model.keras"
)

with open("models/classes.txt", "r") as f:
    classes = f.read().splitlines()


def detect_disease(image_path):
    image = cv2.imread(image_path)

    if image is None:
        raise ValueError("Image Not Found")

    image = cv2.resize(image, (128, 128))
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    image = image.astype("float32") / 255.0
    image = np.expand_dims(image, axis=0)

    prediction = model.predict(image, verbose=0)

    result = np.argmax(prediction)
    confidence = np.max(prediction) * 100

    print("Detected Disease:", classes[result])
    print("Confidence:", round(confidence, 2), "%")

    return classes[result], confidence