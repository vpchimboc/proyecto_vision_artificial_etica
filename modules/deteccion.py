
import streamlit as st
import cv2
import numpy as np
from PIL import Image

def run():
    st.header("🎯 Detección de Objetos (Rostros)")
    file = st.file_uploader("Suba una imagen", type=["jpg", "png"])
    if file:
        image = Image.open(file)
        img = np.array(image)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        )
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)
        for (x, y, w, h) in faces:
            cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 2)
        st.image(img, caption=f"Rostros detectados: {len(faces)}")
