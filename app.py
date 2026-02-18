# -*- coding: utf-8 -*-
# Importación principal de Streamlit para la construcción de la aplicación web
import streamlit as st

# -----------------------------------------------------------------------------
# Control de sesión

# Verifica si se ha iniciado sesión, si no te redirige automáticamente a la 
# página de inicio
# -----------------------------------------------------------------------------

if "usuario" not in st.session_state:
    st.switch_page("pages/0_login.py")

# -----------------------------------------------------------------------------
# Carca de estilos personalizados
# -----------------------------------------------------------------------------

with open("assets/style.css", encoding="utf-8") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# BOotón de cierre de sesión
# -----------------------------------------------------------------------------

if st.button("🔒 Cerrar sesión"):
    st.session_state.clear()
    st.switch_page("pages/0_login.py")

# -----------------------------------------------------------------------------
# Configuración general de la página
# -----------------------------------------------------------------------------

st.set_page_config(page_title="Gestión Instalaciones CR G&P",
    layout="wide")


# -----------------------------------------------------------------------------
# Cabecera visual
# -----------------------------------------------------------------------------

st.image("assets/logo_Naturgy_ppl.png", width=200)

# Título principal
st.markdown("<h1 style='color:#E57200;'>Gestión de Instalaciones de Generación</h1>",
    unsafe_allow_html=True)

# Subtçitulo descriptivo
st.markdown("<h4 style='color:#FFFFFF;'>CR G&P – Plataforma de Datos en AWS</h4>",
    unsafe_allow_html=True)

# Separadr visual
st.markdown("<hr style='border:2px solid #E57200;'>",
    unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# Menú prinicpal (navegación)

# Se crean 5 columnas para organizar los botones de navegación de forma 
# horizontal y estructurada.
# -----------------------------------------------------------------------------

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    if st.button("➕ Alta de instalación", use_container_width=True):
        st.switch_page("pages/4_alta_instalacion.py")

with col2:
    if st.button("🔍 Búsqueda de instalaciones", use_container_width=True):
        st.switch_page("pages/1_busqueda.py")

with col3:
    if st.button("🔍 Búsqueda de instalaciones activas por fechas", use_container_width=True):
        st.switch_page("pages/8_busqueda_por_fechas.py")

with col4:
    if st.button("📊 Dashboard KPIs", use_container_width=True):
        st.switch_page("pages/5_dashboard_kpis.py")
        
with col5:
    if st.button("🚨 Anomalías", use_container_width=True):
        st.switch_page("pages/6_anomalias.py")