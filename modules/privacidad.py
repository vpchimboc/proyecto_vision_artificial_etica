
import streamlit as st
import cv2
import numpy as np
from PIL import Image

def run():
    st.header("🔒 Protección de la Privacidad")
    file = st.file_uploader("Suba una imagen con rostros", type=["jpg", "png"])
    if file:
        image = Image.open(file)
        img = np.array(image)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        )
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in faces:
            face = img[y:y+h, x:x+w]
            face = cv2.GaussianBlur(face, (35, 35), 0)
            img[y:y+h, x:x+w] = face

        st.image(img, caption="Rostros anonimizados")
