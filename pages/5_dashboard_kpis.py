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

st.title("Dashboard de KPIs – Generación Renovable")

# -----------------------------------------------------------------------------
# KPI 1 – Producción últimos 12 meses
# -----------------------------------------------------------------------------
query_12m = """
SELECT SUM(energia_diaria) AS energia_12m
FROM crgp_db.v_instalaciones_mhcil_diario
WHERE date(
        concat(
          cast(anio as varchar), '-',
          lpad(cast(mes as varchar), 2, '0'), '-',
          lpad(cast(dia as varchar), 2, '0')
        )
      ) >= current_date - interval '12' month
"""
energia_12m = run_query(query_12m).iloc[0, 0] or 0

# -----------------------------------------------------------------------------
# KPI 2 – Producción Year To Date
# -----------------------------------------------------------------------------
query_ytd = """
SELECT SUM(energia_diaria) AS energia_ytd
FROM crgp_db.v_instalaciones_mhcil_diario
WHERE anio = year(current_date)
"""
energia_ytd = run_query(query_ytd).iloc[0, 0] or 0

# -----------------------------------------------------------------------------
# KPI 3 – Producción media diaria últimos 12 meses
# -----------------------------------------------------------------------------
query_avg = """
SELECT AVG(energia_diaria) AS media_diaria
FROM crgp_db.v_instalaciones_mhcil_diario
WHERE date(
        concat(
          cast(anio as varchar), '-',
          lpad(cast(mes as varchar), 2, '0'), '-',
          lpad(cast(dia as varchar), 2, '0')
        )
      ) >= current_date - interval '12' month
"""
media_diaria = run_query(query_avg).iloc[0, 0] or 0

# -----------------------------------------------------------------------------
# KPI 4 – Instalaciones activas (SCD TYPE 2)
# -----------------------------------------------------------------------------
query_inst = """
SELECT COUNT(*) AS instalaciones_activas
FROM crgp_db.instalaciones_scd
WHERE es_actual = true
"""
instalaciones_activas = run_query(query_inst).iloc[0, 0]

# -----------------------------------------------------------------------------
# KPI 5 – Producción total histórica
# -----------------------------------------------------------------------------
query_total = """
SELECT SUM(energia_diaria) AS energia_total
FROM crgp_db.v_instalaciones_mhcil_diario
"""
energia_total = run_query(query_total).iloc[0, 0] or 0

# -----------------------------------------------------------------------------
# Visualización de KPIs
# -----------------------------------------------------------------------------
st.subheader("📌 KPIs principales")

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("🔄 Últimos 12 meses (MWh)", f"{round(energia_12m, 2)} MWh")
c2.metric("📅 YTD (MWh)", f"{round(energia_ytd, 2)} MWh")
c3.metric("📈 Media diaria (MWh)", f"{round(media_diaria, 2)} MWh")
c4.metric("🏭 Instalaciones activas", instalaciones_activas)
c5.metric("📚 Total histórico (MWh)", f"{round(energia_total, 2)} MWh")

st.divider()

# -----------------------------------------------------------------------------
# Gráfico 1 – Evolución mensual histórica
# -----------------------------------------------------------------------------
st.subheader("📊 Evolución mensual histórica")

query_mensual = """
SELECT
  anio,
  mes,
  SUM(energia_mensual) AS energia
FROM crgp_db.v_instalaciones_mhcil_mensual
GROUP BY anio, mes
ORDER BY anio, mes
"""
df_mensual = run_query(query_mensual)

# Construcción de fecha a partir de año/mes
df_mensual["fecha"] = pd.to_datetime(
    dict(year=df_mensual.anio, month=df_mensual.mes, day=1)
)

# Visualización temporal
st.line_chart(df_mensual.set_index("fecha")["energia"])

# -----------------------------------------------------------------------------
# Gráfico 2 – Instalaciones activas por mes últimos 12 meses
# -----------------------------------------------------------------------------
st.subheader("🏭 Instalaciones activas por mes (últimos 12 meses)")

query_inst_mensual = """
WITH meses AS (
    SELECT
        date_trunc(
            'month',
            date_add('month', -n, current_date)
        ) AS mes
    FROM UNNEST(sequence(0, 11)) AS t(n)
)
SELECT
    m.mes,
    COUNT(DISTINCT i.cod_cil) AS instalaciones_activas
FROM meses m
LEFT JOIN crgp_db.instalaciones_scd i
    ON i.estado_instalacion = 'ACTIVA'
   AND i.vigencia_desde <= last_day_of_month(m.mes)
   AND (i.vigencia_hasta IS NULL OR i.vigencia_hasta >= m.mes)
GROUP BY m.mes
ORDER BY m.mes;
"""

df_inst_mensual = run_query(query_inst_mensual)

if not df_inst_mensual.empty:
    df_inst_mensual["mes"] = pd.to_datetime(df_inst_mensual["mes"])
    st.line_chart(
        df_inst_mensual.set_index("mes")["instalaciones_activas"]
    )


