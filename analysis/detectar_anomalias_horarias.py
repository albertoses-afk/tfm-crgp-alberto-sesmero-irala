# -*- coding: utf-8 -*-
"""
Detección de anomalías horarias en instalaciones de generación.

- Lectura de medidas horarias desde Athena
- Cálculo de baseline por instalación y hora del día
- Detección de anomalías mediante Z-score
- Persistencia del resultado en S3 en formato Parquet particionado

Autor: Alberto Sesmero Irala
"""

import pandas as pd
import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq

from services.athena_service import run_query

# -----------------------------------------------------------------------------
# Parámetros del modelo
# -----------------------------------------------------------------------------

UMBRAL_Z = 3
MODELO_VERSION = "zscore_horario_v1"

S3_OUTPUT_PATH = "s3://crgp-tfm-data/anomalias/"

# -----------------------------------------------------------------------------
# 1. Extracción de medidas horarias desde Athena
# -----------------------------------------------------------------------------

query_medidas = """
SELECT
    cil,
    year,
    month,
    day,
    hora,
    energia_activa AS energia_horaria
FROM crgp_db.medidas_horarias
WHERE energia_activa IS NOT NULL
"""

df = run_query(query_medidas)

# -----------------------------------------------------------------------------
# 2. Preparación de datos
# -----------------------------------------------------------------------------

# Crear columna fecha
df["fecha"] = pd.to_datetime(df[["year", "month", "day"]])

# Asegurar tipos correctos
df["hora"] = df["hora"].astype(int)
df["energia_horaria"] = df["energia_horaria"].astype(float)

# -----------------------------------------------------------------------------
# 3. Cálculo del baseline por instalación y hora
# -----------------------------------------------------------------------------

baseline = (
    df
    .groupby(["cil", "hora"])["energia_horaria"]
    .agg(
        media_historica="mean",
        std_historica="std"
    )
    .reset_index()
)

# Eliminar horas con desviación nula (evita divisiones por cero)
baseline = baseline[baseline["std_historica"] > 0]

# -----------------------------------------------------------------------------
# 4. Unión del baseline con los datos originales
# -----------------------------------------------------------------------------

df_modelo = df.merge(
    baseline,
    on=["cil", "hora"],
    how="inner"
)

# -----------------------------------------------------------------------------
# 5. Cálculo del Z-score
# -----------------------------------------------------------------------------

df_modelo["z_score"] = (
    (df_modelo["energia_horaria"] - df_modelo["media_historica"]) /
    df_modelo["std_historica"]
)

# -----------------------------------------------------------------------------
# 6. Detección de anomalías
# -----------------------------------------------------------------------------

df_modelo["flag_anomalia"] = df_modelo["z_score"].abs() > UMBRAL_Z

df_modelo["tipo_anomalia"] = np.where(
    df_modelo["z_score"] > UMBRAL_Z,
    "POSITIVA",
    np.where(
        df_modelo["z_score"] < -UMBRAL_Z,
        "NEGATIVA",
        None
    )
)

# -----------------------------------------------------------------------------
# 7. Metadatos del modelo
# -----------------------------------------------------------------------------

df_modelo["modelo_version"] = MODELO_VERSION
df_modelo["fecha_proceso"] = pd.Timestamp.now()

# -----------------------------------------------------------------------------
# 8. Dataset final de anomalías
# -----------------------------------------------------------------------------

df_anomalias = df_modelo[[
    "cil",
    "fecha",
    "hora",
    "energia_horaria",
    "media_historica",
    "std_historica",
    "z_score",
    "flag_anomalia",
    "tipo_anomalia",
    "modelo_version",
    "fecha_proceso"
]].copy()

# -----------------------------------------------------------------------------
# 9. Columnas de partición
# -----------------------------------------------------------------------------

df_anomalias["year"] = df_anomalias["fecha"].dt.year
df_anomalias["month"] = df_anomalias["fecha"].dt.month

# -----------------------------------------------------------------------------
# 10. Escritura en S3 en formato Parquet particionado
# -----------------------------------------------------------------------------

table = pa.Table.from_pandas(df_anomalias)

pq.write_to_dataset(
    table,
    root_path=S3_OUTPUT_PATH,
    partition_cols=["year", "month"]
)

# -----------------------------------------------------------------------------
# 11. Resumen de resultados
# -----------------------------------------------------------------------------

print("Proceso de detección de anomalías finalizado correctamente")
print(f"Total registros analizados: {len(df_modelo)}")
print(f"Total anomalías detectadas: {df_anomalias['flag_anomalia'].sum()}")
print(f"Datos guardados en: {S3_OUTPUT_PATH}")
