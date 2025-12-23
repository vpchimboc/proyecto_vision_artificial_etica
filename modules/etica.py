
import streamlit as st

def run():
    st.header("⚖️ Análisis Ético del Sistema")

    consentimiento = st.radio(
        "¿Existe consentimiento para el uso de las imágenes?",
        ["Sí", "No"]
    )

    finalidad = st.selectbox(
        "Finalidad del sistema",
        ["Educativa", "Seguridad", "Comercial", "Investigación"]
    )

    riesgo = st.slider("Nivel de riesgo ético percibido", 1, 5, 3)

    if st.button("Generar reflexión"):
        st.subheader("📝 Conclusión ética")
        st.write(f'''
        El sistema tiene una finalidad **{finalidad}**.
        El consentimiento es **{consentimiento}**.
        El nivel de riesgo ético se considera **{riesgo}/5**.

        Se recomienda aplicar principios de transparencia,
        minimización de datos y responsabilidad.
        ''')
