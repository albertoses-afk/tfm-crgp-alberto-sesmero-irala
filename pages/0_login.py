# -*- coding: utf-8 -*-
import streamlit as st
from services.auth_service import autenticar_usuario

# -----------------------------------------------------------------------------
# Apariencia
# -----------------------------------------------------------------------------
with open("assets/style.css", encoding="utf-8") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.image("assets/logo_Naturgy_ppl.png", width=200)

# -----------------------------------------------------------------------------
# Título y navegación
# -----------------------------------------------------------------------------
st.set_page_config(page_title="Login - CR G&P", layout="centered")

st.title("🔐 Acceso a la aplicación")

if "usuario" in st.session_state:
    st.success(f"Sesión iniciada como {st.session_state.usuario['username']}")
    if st.button("➡️ Entrar a la aplicación"):
        st.switch_page("app.py")
    st.stop()

# -----------------------------------------------------------------------------
# Formulario de inicio de sesión
# -----------------------------------------------------------------------------

with st.form("login_form"):
    username = st.text_input("Usuario")
    password = st.text_input("Contraseña", type="password")
    submit = st.form_submit_button("Iniciar sesión")

if submit:
    usuario = autenticar_usuario(username, password)

    if usuario is None:
        st.error("Usuario o contraseña incorrectos")
    else:
        st.session_state.usuario = usuario
        st.success("Login correcto")
        st.switch_page("app.py")
