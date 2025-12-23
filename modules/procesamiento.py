
import streamlit as st
import cv2
import numpy as np
from PIL import Image

def run():
    st.header("🖼️ Procesamiento Básico de Imágenes")
    file = st.file_uploader("Suba una imagen", type=["jpg", "png"])
    if file:
        image = Image.open(file)
        img = np.array(image)
        st.image(img, caption="Imagen original", use_column_width=True)

        option = st.selectbox(
            "Seleccione una operación",
            ["Escala de grises", "Desenfoque", "Detección de bordes"]
        )

        if option == "Escala de grises":
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            st.image(gray)
        elif option == "Desenfoque":
            k = st.slider("Nivel de desenfoque", 1, 25, 5, step=2)
            blur = cv2.GaussianBlur(img, (k, k), 0)
            st.image(blur)
        elif option == "Detección de bordes":
            edges = cv2.Canny(img, 100, 200)
            st.image(edges)
