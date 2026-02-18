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
}

campo_label = st.selectbox("Campo de búsqueda", campos.keys())
valor = st.text_input("Valor a buscar")
tipo = st.radio("Tipo de búsqueda", ["Igual a", "Contiene"])

# -----------------------------------------------------------------------------
# Ejecución de búsqueda
# -----------------------------------------------------------------------------

if st.button("Buscar"):
    columna = campos[campo_label]

    if tipo == "Igual a":
        filtro = f"{columna} = '{valor}'"
    else:
        filtro = f"LOWER({columna}) LIKE LOWER('%{valor}%')"
    # Query con lógica SCD (Slowly Changing Dimension): Se obtiene únicamente
    # el último registro por cod_cil
    query = f"""
    SELECT *
    FROM (
        SELECT *,
               ROW_NUMBER() OVER (
                   PARTITION BY cod_cil
                   ORDER BY fecha_modificacion DESC
               ) AS rn
        FROM crgp_db.instalaciones_scd
        WHERE {filtro}
    )
    WHERE rn = 1
    """
    
    # Ejecución contra Athena
    st.session_state.df_resultados = run_query(query)

    if not st.session_state.df_resultados.empty:
        st.session_state.selected_cil = (st.session_state.df_resultados.iloc[0]["cod_cil"])
        if st.session_state.df_resultados is not None: 
            # Caso sin resultados
            if st.session_state.df_resultados.empty:
                st.warning("No se han encontrado resultados.")

            else:
                st.switch_page("pages/3_editar_instalacion.py")
        

        