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

# -----------------------------------------------------------------------------
# Título y navegación
# -----------------------------------------------------------------------------
if st.button("🏠 Inicio"):
    st.switch_page("app.py")

st.title("🚨 Análisis de anomalías de generación")

# -----------------------------------------------------------------------------
# Filtros dinámicos
# -----------------------------------------------------------------------------

with st.expander("Filtros", expanded=True):
    cil = st.text_input("Filtrar por CIL (opcional)")
    solo_anomalias = st.checkbox("Mostrar solo anomalías", value=True)

# -----------------------------------------------------------------------------
# Construcción de Query base
# -----------------------------------------------------------------------------

query_base = """
SELECT
    cil,
    hora,
    energia_horaria,
    media_historica,
    std_historica,
    z_score,
    flag_anomalia,
    tipo_anomalia,
    year,
    month
FROM crgp_db.anomalias_generacion_horaria
"""

condiciones = []
# Filtro opcional por instalación
if cil:
    condiciones.append(f"cil = '{cil}'")
# Filtro opcional solo anomalías
if solo_anomalias:
    condiciones.append("flag_anomalia = true")
# Se construye cláusula WHERE solo si hay filtros
if condiciones:
    query_base += " WHERE " + " AND ".join(condiciones)

df = run_query(query_base)

# Construcción de fecha mensual para análisis temporal
df["fecha"] = pd.to_datetime(
    df["year"].astype(str) + "-" +
    df["month"].astype(str).str.zfill(2) + "-01"
)

# -----------------------------------------------------------------------------
# DataFrame completo (para KPIs globales)
# -----------------------------------------------------------------------------
# Se consulta dataset completo para métricas generales independientemente de 
# los filtros seleccionados.
query_total = """
SELECT
    cil,
    hora,
    energia_horaria,
    media_historica,
    std_historica,
    z_score,
    flag_anomalia,
    tipo_anomalia,
    year,
    month
FROM crgp_db.anomalias_generacion_horaria
"""

df_total = run_query(query_total)


# -----------------------------------------------------------------------------
# KPIs (Nivel 1 + Energía afectada)
# -----------------------------------------------------------------------------

if df.empty:
    st.warning("No hay datos para los filtros seleccionados.")
    st.stop()

# Total registros analizados
total_registros = len(df_total)
# Total anomalías detectadas
total_anomalias = df_total["flag_anomalia"].sum()
# Porcentaje sobre total
porcentaje_anomalias = (total_anomalias / total_registros) * 100

# Última anomalía detectada según filtros
ultima_anomalia = (
    df[df["flag_anomalia"]]
    .sort_values("fecha", ascending=False)
    .head(1)["fecha"]
    .values
)

# Energía afectada
energia_afectada = (
    df[df["flag_anomalia"]]
    .assign(delta=lambda x: abs(x["energia_horaria"] - x["media_historica"]))
    ["delta"]
    .sum()
)

# -----------------------------------------------------------------------------
# Visualización KPIs principales
# -----------------------------------------------------------------------------
col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("🔍 Registros analizados", int(total_registros))
col2.metric("🚨 Anomalías", int(total_anomalias))
col3.metric("📉 % anomalías", f"{porcentaje_anomalias:.2f} %")
col4.metric(
    "🕒 Última anomalía",
    str(ultima_anomalia[0]) if len(ultima_anomalia) > 0 else "—"
)
col5.metric("⚡ Energía afectada", f"{energia_afectada:.1f} kWh")

st.markdown("---")

# -----------------------------------------------------------------------------
# Tabla de anomalías
# -----------------------------------------------------------------------------

st.subheader("📋 Detalle de anomalías")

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
        border: 1px solid #DDD;
    }
    td {
        background-color: white;
        color: black;
        padding: 6px;
        text-align: center !important;
        border: 1px solid #DDD;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown(
    df.sort_values(["year", "month", "hora"], ascending=False)
      .to_html(index=True),
    unsafe_allow_html=True
)

st.markdown("---")

# -----------------------------------------------------------------------------
# Nivel 2 - Instalaciones con más anomalías
# -----------------------------------------------------------------------------

st.subheader("🏭 Instalaciones con más anomalías")

df_instalaciones = (
    df[df["flag_anomalia"]]
    .groupby("cil")
    .size()
    .reset_index(name="n_anomalias")
    .sort_values("n_anomalias", ascending=False)
    .head(10)
)

if not df_instalaciones.empty:
    st.bar_chart(
        df_instalaciones.set_index("cil")["n_anomalias"]
    )

# -----------------------------------------------------------------------------
# Nivel 2 - Horas del día con más anomalías
# -----------------------------------------------------------------------------

st.subheader("⏰ Horas del día con más anomalías")

df_horas = (
    df[df["flag_anomalia"]]
    .groupby("hora")
    .size()
    .reset_index(name="n_anomalias")
    .sort_values("hora")
)

if not df_horas.empty:
    st.bar_chart(
        df_horas.set_index("hora")["n_anomalias"]
    )

# -----------------------------------------------------------------------------
# Evolución temporal
# -----------------------------------------------------------------------------

st.subheader("📈 Evolución temporal de anomalías")

df_time = (
    df[df["flag_anomalia"]]
    .groupby(["year", "month"])
    .size()
    .reset_index(name="n_anomalias")
)

if not df_time.empty:
    # Construcción de periodo YYYY-MM
    df_time["periodo"] = (
        df_time["year"].astype(str) + "-" +
        df_time["month"].astype(str).str.zfill(2)
    )

    st.line_chart(
        df_time.set_index("periodo")["n_anomalias"]
    )


