# -*- coding: utf-8 -*-
import streamlit as st
# Servicio de acceso a datos (Amazon Athena)
from services.athena_service import run_query

# -----------------------------------------------------------------------------
# Apariencia
# -----------------------------------------------------------------------------

with open("assets/style.css", encoding="utf-8") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.image("assets/logo_Naturgy_ppl.png", width=200)


# -----------------------------------------------------------------------------
# Usuario autenticado
# -----------------------------------------------------------------------------

if "usuario" not in st.session_state:
    st.switch_page("pages/0_login.py")

# Botón de cierre de sesión
if st.button("🔒 Cerrar sesión"):
    st.session_state.clear()
    st.switch_page("pages/0_login.py")

# -----------------------------------------------------------------------------
# Título y navegación
# -----------------------------------------------------------------------------
st.title("🔍 Búsqueda de instalaciones")

# Botón de retorno al menú principal
if st.button("🏠 Inicio"):
    st.switch_page("app.py")

# -----------------------------------------------------------------------------
# Inicializar estado
# -----------------------------------------------------------------------------
if "df_resultados" not in st.session_state:
    st.session_state.df_resultados = None

if "selected_cil" not in st.session_state:
    st.session_state.selected_cil = None

# -----------------------------------------------------------------------------
# Formulario de búsqueda
# -----------------------------------------------------------------------------
campos = {
    "Cod CIL": "cod_cil",
    "Titular": "titular",
    "Cod PF": "pf",
    "Cod Central": "cod_central",
    "Descripción Instalación": "nombre_central",
}

campos_seleccionados = st.multiselect("Campos de búsqueda", options=list(campos.keys()))

tipo = st.radio("Tipo de búsqueda", ["Igual a", "Contiene"])

# Diccionario donde guardaremos los valores introducidos
valores_busqueda = {}

# Generar un input por cada campo seleccionado
for campo_label in campos_seleccionados:
    valores_busqueda[campo_label] = st.text_input(f"Valor para {campo_label}",
        key=f"input_{campo_label}")

# -----------------------------------------------------------------------------
# Ejecución de búsqueda
# -----------------------------------------------------------------------------

if st.button("Buscar"):

    filtros = []

    for campo_label, valor in valores_busqueda.items():

        if valor:  # Solo si el usuario ha introducido algo
            columna = campos[campo_label]

            if tipo == "Igual a":
                filtros.append(f"{columna} = '{valor}'")
            else:
                filtros.append(f"LOWER({columna}) LIKE LOWER('%{valor}%')")

    if not filtros:
        st.warning("Introduce al menos un valor de búsqueda.")
        st.stop()

    where_clause = " AND ".join(filtros)

    query = f"""
    WITH ultimos_registros AS (
        SELECT *,
               ROW_NUMBER() OVER (
                   PARTITION BY cod_cil
                   ORDER BY fecha_modificacion DESC
               ) AS rn
        FROM crgp_db.instalaciones_scd
    )
    
    SELECT *
    FROM ultimos_registros
    WHERE rn = 1
    AND {where_clause}
    """

    st.session_state.df_resultados = run_query(query)

    if st.session_state.df_resultados is not None:

        if st.session_state.df_resultados.empty:
            st.warning("No se han encontrado resultados.")
        else:
            st.session_state.selected_cil = (
                st.session_state.df_resultados.iloc[0]["cod_cil"]
            )
            st.switch_page("pages/3_editar_instalacion.py")

        