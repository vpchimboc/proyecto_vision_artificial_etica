
import streamlit as st
from modules import procesamiento, deteccion, privacidad, etica

st.set_page_config(page_title="Visión Artificial Ética", layout="wide")

st.title("🧠 Sistema Ético de Visión Artificial")
st.write("Proyecto integrador – Visión Artificial y Ética en IA")

menu = st.sidebar.selectbox(
    "Seleccione un módulo",
    [
        "Procesamiento de Imágenes",
        "Detección de Objetos",
        "Privacidad de Datos",
        "Análisis Ético"
    ]
)

if menu == "Procesamiento de Imágenes":
    procesamiento.run()
elif menu == "Detección de Objetos":
    deteccion.run()
elif menu == "Privacidad de Datos":
    privacidad.run()
elif menu == "Análisis Ético":
    etica.run()
