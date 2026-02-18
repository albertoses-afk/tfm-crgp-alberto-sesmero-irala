# -*- coding: utf-8 -*-
import streamlit as st

# Servicio de acceso a datos (Athena)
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

if st.button("🔒 Cerrar sesión"):
    st.session_state.clear()
    st.switch_page("pages/0_login.py")

# -----------------------------------------------------------------------------
# Título y navegación
# -----------------------------------------------------------------------------
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("⬅️ Volver a busqueda"):
        st.switch_page("pages/1_busqueda.py")
        
with col2:
    if st.button("⬅️ Ficha instalación"):
        st.switch_page("pages/2_ficha_instalacion.py")

with col3:
    if st.button("🏠 Inicio"):
        st.switch_page("app.py")

st.title("📜 Histórico de vigencias de la instalación")

# -----------------------------------------------------------------------------
# Validación de contexto
# -----------------------------------------------------------------------------
# Se requiere que exista un CIL seleccionado previamente en la pantalla de búsqueda.

if "selected_cil" not in st.session_state or st.session_state.selected_cil is None:
    st.error("No hay ninguna instalación seleccionada.")
    st.stop()

cod_cil = st.session_state.selected_cil

# -----------------------------------------------------------------------------
# Consulta histórico completo
# -----------------------------------------------------------------------------
# Se recuperan todas las versiones de la instalación, ordenadas por 
# fecha_modificacion descendente. Cada fila representa una edición distinta.

query_historico = f"""
SELECT
    cod_cil,
    estado_instalacion,
    titular,
    cif,
    numero_contrato,
    vigencia_desde,
    vigencia_hasta,
    es_actual,
    usuario_creacion,
    fecha_creacion,
    usuario_modificacion,
    fecha_modificacion
FROM crgp_db.instalaciones_scd
WHERE cod_cil = '{cod_cil}'
ORDER BY fecha_modificacion DESC
"""

df_hist = run_query(query_historico)

if df_hist.empty:
    st.warning("No hay histórico disponible para esta instalación.")
    st.stop()

# -----------------------------------------------------------------------------
# Estilo corporativo de tabla
# -----------------------------------------------------------------------------
# Se aplica un css personalizado para la tabla.

st.markdown(
    """
    <style>
    table {
        width: 100%;
        border-collapse: collapse;
        background-color: white;
    }
    th {
        background-color: #0B2A3B;
        color: white;
        padding: 8px;
        text-align: center !important;
    }
    td {
        background-color: #0E3A55;
        color: white;
        padding: 6px;
        text-align: center !important;
    }

    /* Fila activa */
    tr.fila-activa td {
        background-color: #2E7D32 !important;  /* verde */
        color: white !important;
        font-weight: bold;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# -----------------------------------------------------------------------------
# Mostrar histórico
# -----------------------------------------------------------------------------

# Marcar fila activa
df_hist["__row_class__"] = df_hist["es_actual"].apply(
    lambda x: "fila-activa" if x else ""
)

# Convertir DataFrame a HTML
html_table = df_hist.drop(columns=["__row_class__"]).to_html(
    index=False,
    escape=False
)

# Se inyecta la clase CSS en la fila activa (solo puede existir una en el modelo 
# SCD Type 2)
for _, row in df_hist.iterrows():
    if row["es_actual"]:
        html_table = html_table.replace(
            "<tr>",
            f'<tr class="{row["__row_class__"]}">',
            1
        )
        break

st.markdown(html_table, unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# Leyenda explicativa
# -----------------------------------------------------------------------------
st.markdown(
    """
    **Notas:**
    - Cada fila representa una edidicón distinta de la instalación.
    - La fila resaltada en verde corresponde a la vigencia activa.
    - Las fechas de modificación se registran al cerrar una vigencia.
    """
)
