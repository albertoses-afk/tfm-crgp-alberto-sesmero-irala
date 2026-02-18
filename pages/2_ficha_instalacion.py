# -*- coding: utf-8 -*-
import streamlit as st
import pandas as pd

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

usuario = st.session_state.usuario["username"]

# Botón de cierre de sesión
if st.button("🔒 Cerrar sesión"):
    st.session_state.clear()
    st.switch_page("pages/0_login.py")

# -----------------------------------------------------------------------------
# Título y navegación
# -----------------------------------------------------------------------------
st.title("📄 Ficha de instalación")

# Botón de retorno al menú de búsqueda
if st.button("⬅️ Volver a búsqueda"):
    st.switch_page("pages/1_busqueda.py")

# -----------------------------------------------------------------------------
# Recuperar instalación seleccionada
# -----------------------------------------------------------------------------
# Recupera el CIL seleccionado en la pantalla de busqueda
cod_cil = st.session_state.get("selected_cil")

if not cod_cil:
    st.warning("No hay instalación seleccionada.")
    st.stop()

# -----------------------------------------------------------------------------
# Última información de la instalación (SCD TYPE 2)
# -----------------------------------------------------------------------------

# Se obtiene únicamente la versión más reciente
query_inst = f"""
SELECT *
FROM crgp_db.instalaciones_scd
WHERE cod_cil = '{cod_cil}'
ORDER BY fecha_modificacion DESC
LIMIT 1
"""

df_inst = run_query(query_inst)

if df_inst.empty:
    st.error("No se ha encontrado información de la instalación.")
    st.stop()

# Registro activo (última vigencia)
inst = df_inst.iloc[0]

# -----------------------------------------------------------------------------
# Visualización estado de la instalación
# -----------------------------------------------------------------------------
if inst["estado_instalacion"] == "ACTIVA":
    st.success("🟢 Instalación ACTIVA")
else:
    st.warning("⚪ Instalación HISTÓRICA / NO ACTIVA")

# -----------------------------------------------------------------------------
# Datos generales
# -----------------------------------------------------------------------------
st.subheader("Datos generales")

# Presentación estructurada en dos columnas
col1, col2 = st.columns(2)

with col1:
    st.write("**CIL:**", inst["cod_cil"])
    st.write("**Código Central:**", inst["cod_central"])
    st.write("**Nombre Central:**", inst["nombre_central"])
    st.write("**Punto Frontera (PF):**", inst["pf"])

with col2:
    st.write("**Titular:**", inst["titular"])
    st.write("**CIF:**", inst["cif"])
    st.write("**Código SAP:**", inst["codigo_sap"])
    st.write("**Número de contrato:**", inst["numero_contrato"])

# -----------------------------------------------------------------------------
# Observaciones
# -----------------------------------------------------------------------------

st.subheader("📝 Observaciones")

# Uso de formulario para evitar ejecuciones automáticas
with st.form("anadir_instalacion"):
    st.markdown("---")
    st.subheader("📝 Añadir observación")
    
    nueva_observacion = st.text_area("Escribe una observación (opcional)")

    submit = st.form_submit_button("Guardar Observación")

if submit:
    # -------------------------------------------------------------------------
    # Guardar observación si se ha escrito
    # -------------------------------------------------------------------------
    if nueva_observacion.strip() != "":
        query_obs_insert = f"""
        INSERT INTO crgp_db.instalaciones_observaciones
        VALUES (
            '{cod_cil}',
            current_timestamp,
            '{usuario}',
            '{nueva_observacion.replace("'", "''")}'
        )
        """
        run_query(query_obs_insert)

# Recuperar observaciones existentes
query_obs = f"""
SELECT fecha_observacion, usuario, observacion
FROM crgp_db.instalaciones_observaciones
WHERE cod_cil = '{cod_cil}'
ORDER BY fecha_observacion DESC
"""

df_obs = run_query(query_obs)

if df_obs.empty:
    st.info("No hay observaciones registradas.")
else:
    for _, row in df_obs.iterrows():
        st.markdown(f"""
        **📅 {row['fecha_observacion']} — 👤 {row['usuario']}**  
        {row['observacion']}
        """)

# -----------------------------------------------------------------------------
# Botones de navegación
# -----------------------------------------------------------------------------
st.markdown("---")
col_nav1, col_nav2 = st.columns(2)

with col_nav1:
    if st.button("✏️ Editar instalación"):
        st.switch_page("pages/3_editar_instalacion.py")

with col_nav2:
    if st.button("📜 Ver histórico de vigencias"):
        st.switch_page("pages/7_historico_instalacion.py")

st.markdown("---")

# -----------------------------------------------------------------------------
# Histórico de vigencias (SCD TYPE 2)
# -----------------------------------------------------------------------------
st.markdown("---")
st.subheader("📜 Histórico de vigencias de la instalación")

query_hist = f"""
SELECT
    vigencia_desde,
    vigencia_hasta,
    estado_instalacion,
    titular,
    cif,
    numero_contrato,
    es_actual,
    usuario_creacion,
    fecha_creacion,
    usuario_modificacion,
    fecha_modificacion
FROM crgp_db.instalaciones_scd
WHERE cod_cil = '{cod_cil}'
ORDER BY fecha_modificacion DESC
"""

df_hist = run_query(query_hist)

if not df_hist.empty:

    # Convertimos booleano para estilo
    df_hist["es_actual"] = df_hist["es_actual"].astype(str)

    # Resaltamos la fila vigente (es_actual=True)
    def estilo_filas(row):
        if row["es_actual"] == "True":
            return ["background-color: #C6EFCE; color: black"] * len(row)
        else:
            return [""] * len(row)

    df_styled = df_hist.style.apply(estilo_filas, axis=1)

    with st.expander("Ver histórico de vigencias"):
        st.markdown(
            df_styled.to_html(index=False),
            unsafe_allow_html=True
        )

    st.markdown(
        """
        **Notas:**
        - Cada fila representa una edición distinta de la instalación.
        - Solo una fila puede estar marcada como vigente (`es_actual = True`).
        - Los cambios de titularidad, contrato o estado generan nuevas vigencias.
        """,
        unsafe_allow_html=True
    )

else:
    st.info("No hay histórico de vigencias disponible para esta instalación.")


# -----------------------------------------------------------------------------
# KPIs de generación
# -----------------------------------------------------------------------------

st.markdown("---")
st.subheader("📊 KPIs de generación")

# Métricas agregadas
query_kpis = f"""
SELECT
    SUM(energia_diaria) AS energia_total,
    AVG(energia_diaria) AS energia_media_diaria,
    MAX(energia_diaria) AS energia_max_diaria
FROM crgp_db.v_instalaciones_mhcil_diario
WHERE cod_cil = '{cod_cil}'
"""

df_kpis = run_query(query_kpis)

if not df_kpis.empty:
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Energía total",
        f"{int(df_kpis.iloc[0]['energia_total']):,} kWh"
    )

    col2.metric(
        "Media diaria",
        f"{int(df_kpis.iloc[0]['energia_media_diaria']):,} kWh"
    )

    col3.metric(
        "Máximo diario",
        f"{int(df_kpis.iloc[0]['energia_max_diaria']):,} kWh"
    )

# -----------------------------------------------------------------------------
# Evolución Diaria (gráfico)
# -----------------------------------------------------------------------------

st.markdown("---")
st.subheader("📈 Evolución diaria de la generación")

# Construcción de fecha a partir de año/mes/dia
query_diario = f"""
SELECT
    DATE_PARSE(
        CAST(anio AS VARCHAR) || '-' ||
        LPAD(CAST(mes AS VARCHAR), 2, '0') || '-' ||
        LPAD(CAST(dia AS VARCHAR), 2, '0'),
        '%Y-%m-%d'
    ) AS fecha,
    energia_diaria
FROM crgp_db.v_instalaciones_mhcil_diario
WHERE cod_cil = '{cod_cil}'
ORDER BY fecha
"""

df_diario = run_query(query_diario)

if not df_diario.empty:
    st.line_chart(
        df_diario.set_index("fecha")["energia_diaria"]
    )


# -----------------------------------------------------------------------------
# Tabla Diaria
# -----------------------------------------------------------------------------

st.markdown("---")
st.subheader("📅 Detalle diario de generación")

query_diario_tabla = f"""
SELECT
    anio,
    mes,
    dia,
    energia_diaria
FROM crgp_db.v_instalaciones_mhcil_diario
WHERE cod_cil = '{cod_cil}'
ORDER BY anio, mes, dia
"""

df_diario_tabla = run_query(query_diario_tabla)

if not df_diario_tabla.empty:

    with st.expander("Ver detalle diario"):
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
            </style>
            """,
            unsafe_allow_html=True
        )

        st.markdown(
            df_diario_tabla.to_html(index=False),
            unsafe_allow_html=True
        )


# -----------------------------------------------------------------------------
# Tabla Mensual
# -----------------------------------------------------------------------------

st.markdown("---")
st.subheader("📅 Resumen mensual")

query_mensual = f"""
SELECT
    anio,
    mes,
    energia_mensual
FROM crgp_db.v_instalaciones_mhcil_mensual
WHERE cod_cil = '{cod_cil}'
ORDER BY anio, mes
"""

df_mensual = run_query(query_mensual)

if not df_mensual.empty:

    with st.expander("Ver detalle mensual"):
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
            </style>
            """,
            unsafe_allow_html=True
        )

        st.markdown(
            df_mensual.to_html(index=False),
            unsafe_allow_html=True
        )

