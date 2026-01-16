import cv2
import numpy as np
import pickle
from flask import Flask, request, jsonify
from tensorflow.keras.models import load_model

IMG_SIZE = 64

app = Flask(__name__)

model = load_model("model.h5")

with open("labels.pkl", "rb") as f:
    labels = pickle.load(f)

@app.route("/predict", methods=["POST"])
def predict():
    file = request.files["image"]
    img = np.frombuffer(file.read(), np.uint8)
    img = cv2.imdecode(img, cv2.IMREAD_COLOR)
    img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
    img = img / 255.0
    img = np.expand_dims(img, axis=0)

    prediction = model.predict(img)
    class_id = np.argmax(prediction)

    return jsonify({
        "prediction": labels[class_id]
    })

if __name__ == "__main__":
    app.run(debug=True)
