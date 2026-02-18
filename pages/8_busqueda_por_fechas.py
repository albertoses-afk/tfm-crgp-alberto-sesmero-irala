# -*- coding: utf-8 -*-
import streamlit as st
from datetime import date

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

# -----------------------------------------------------------------------------
# Título y navegación
# -----------------------------------------------------------------------------

col1, col2 = st.columns(2)

with col1:
    if st.button("🔒 Cerrar sesión"):
        st.session_state.clear()
        st.switch_page("pages/0_login.py")
with col2:   
    if st.button("🏠 Inicio"):
        st.switch_page("app.py")

st.title("📅 Instalaciones activas entre fechas")

# -----------------------------------------------------------------------------
# Selección del rango temporal
# -----------------------------------------------------------------------------

col_date_1, col_date_2 = st.columns(2)

with col_date_1:
    fecha_desde = st.date_input("Activas desde", date(2020, 1, 1))

with col_date_2:
    fecha_hasta = st.date_input("Hasta", date.today())

buscar = st.button("Buscar instalaciones")

# -----------------------------------------------------------------------------
# Consulta con reconstrucción histórica (SCD Type 2)
# -----------------------------------------------------------------------------

if buscar:
    # Lógica usada:
    # Se consideran instalaciones ACTIVAS cuya vigencia:
    # - Empiece antes o en la fecha_hasta
    # - No haya terminado antes de fecha_desde
    #
    # Esto permite reconstruir correctamente el estado histórico
    # dentro del rango solicitado.
    query = f"""
    WITH instalaciones_filtradas AS (
        SELECT *,
               ROW_NUMBER() OVER (
                   PARTITION BY cod_cil
                   ORDER BY vigencia_desde DESC
               ) AS rn
        FROM crgp_db.instalaciones_scd
        WHERE estado_instalacion = 'ACTIVA'
          AND vigencia_desde <= DATE '{fecha_hasta}'
          AND (vigencia_hasta IS NULL OR vigencia_hasta >= DATE '{fecha_desde}')
    )

    SELECT
        cod_cil,
        nombre_central,
        titular,
        municipio,
        potencia_pico,
        estado_instalacion,
        vigencia_desde,
        vigencia_hasta
    FROM instalaciones_filtradas
    WHERE rn = 1
    ORDER BY municipio, nombre_central
    """

    df = run_query(query)

    # Resultados
    
    if df.empty:
        st.warning("No hay instalaciones activas en ese rango de fechas.")
    else:
        st.success(f"{len(df)} instalaciones encontradas")
        tabla_html = df.to_html(index=False)

        st.markdown(
            f"""
            <div style="overflow-x:auto; width:100%;">
                {tabla_html}
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("---")
        st.info(f"🔎 {len(df)} instalaciones encontradas entre {fecha_desde} y {fecha_hasta}")

