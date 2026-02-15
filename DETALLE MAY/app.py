import streamlit as st
import pandas as pd

# Configuración de la página
st.set_page_config(page_title="Buscador Político", page_icon="⚖️")

st.title("🔍 Analizador de Conceptos Políticos")
st.write("Introduce un término para obtener una definición rápida.")

# Diccionario de ejemplo (aquí podrías conectar una base de datos o API)
conceptos = {
    "Hegemonía": "Dirección suprema, preeminencia de un Estado sobre otros. (Gramsci)",
    "Contrato Social": "Acuerdo real o hipotético realizado en el interior de un grupo por sus miembros. (Rousseau)",
    "Poder": "Capacidad de un individuo para influir en el comportamiento de otros. (Weber)"
}

# Interfaz de usuario
busqueda = st.text_input("¿Qué concepto buscas?", placeholder="Ej: Poder")

if busqueda:
    resultado = conceptos.get(busqueda.capitalize(), "Concepto no encontrado en la base local.")
    st.info(f"**Resultado:** {resultado}")

# Botón extra para descargar datos (muy útil para tus tareas)
if st.button("Generar reporte PDF (Simulado)"):
    st.success("Reporte generado con éxito.")