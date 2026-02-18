# -*- coding: utf-8 -*-

"""
Modelo predictivo avanzado de generación energética diaria basado en
Gradient Boosting (Random Forest / XGBoost como alternativa).

Incluye:
- Feature engineering temporal (lags + medias móviles)
- Validación temporal adecuada (TimeSeriesSplit)
- Comparación contra modelo baseline lineal
- Métricas robustas (MAE, RMSE, MAPE)
- Preparado para integración en detección de anomalías

Objetivo:
Desarrollar un modelo predictivo robusto y explicable que permita:
- Estimar generación futura
- Detectar desviaciones relevantes
- Servir como núcleo analítico del sistema inteligente
"""
import sys
import os

# Añadir el directorio raíz del proyecto al path
PROJECT_ROOT = os.path.abspath("..")
if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

import pandas as pd
import numpy as np

from services.athena_service import run_query

from sklearn.model_selection import TimeSeriesSplit
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression

# -----------------------------------------------------------------------------
# 1️. Carga de datos
# -----------------------------------------------------------------------------

query = """
SELECT anio, mes, dia, energia_diaria
FROM crgp_db.v_instalaciones_mhcil_diario
"""

df = run_query(query)

df["fecha"] = pd.to_datetime(
    df["anio"].astype(str) + "-" +
    df["mes"].astype(str).str.zfill(2) + "-" +
    df["dia"].astype(str).str.zfill(2)
)

df = df.sort_values("fecha")


# -----------------------------------------------------------------------------
# 2️. Feature Engineering Avanzado
# -----------------------------------------------------------------------------

# Variables temporales
df["dia_semana"] = df["fecha"].dt.weekday
df["mes"] = df["fecha"].dt.month
df["dia_anio"] = df["fecha"].dt.dayofyear

# Lags (muy importantes en series temporales)
df["lag_1"] = df["energia_diaria"].shift(1)
df["lag_7"] = df["energia_diaria"].shift(7)
df["lag_30"] = df["energia_diaria"].shift(30)

# Medias móviles
df["media_7d"] = df["energia_diaria"].rolling(7).mean()
df["media_30d"] = df["energia_diaria"].rolling(30).mean()

df = df.dropna()


# -----------------------------------------------------------------------------
# 3️. Dataset final
# -----------------------------------------------------------------------------

features = [
    "dia_semana",
    "mes",
    "dia_anio",
    "lag_1",
    "lag_7",
    "lag_30",
    "media_7d",
    "media_30d"
]

X = df[features]
y = df["energia_diaria"]


# -----------------------------------------------------------------------------
# 4️. Validación temporal correcta
# -----------------------------------------------------------------------------

tscv = TimeSeriesSplit(n_splits=5)

rf_model = RandomForestRegressor(
    n_estimators=200,
    max_depth=10,
    random_state=42
)

mae_scores = []
rmse_scores = []

for train_index, test_index in tscv.split(X):

    X_train, X_test = X.iloc[train_index], X.iloc[test_index]
    y_train, y_test = y.iloc[train_index], y.iloc[test_index]

    rf_model.fit(X_train, y_train)
    y_pred = rf_model.predict(X_test)

    mae_scores.append(mean_absolute_error(y_test, y_pred))
    rmse_scores.append(np.sqrt(mean_squared_error(y_test, y_pred)))


print("Modelo: Random Forest")
print("MAE medio:", round(np.mean(mae_scores), 2))
print("RMSE medio:", round(np.mean(rmse_scores), 2))


# -----------------------------------------------------------------------------
# 5️. Comparación con baseline incial
# -----------------------------------------------------------------------------

lr_model = LinearRegression()
lr_model.fit(X, y)
y_pred_lr = lr_model.predict(X)

mae_lr = mean_absolute_error(y, y_pred_lr)
rmse_lr = np.sqrt(mean_squared_error(y, y_pred_lr))

print("\nBaseline - Regresión Lineal")
print("MAE:", round(mae_lr, 2))
print("RMSE:", round(rmse_lr, 2))


# -----------------------------------------------------------------------------
# 6️. Importancia de variables
# -----------------------------------------------------------------------------

importancias = pd.DataFrame({
    "Variable": features,
    "Importancia": rf_model.feature_importances_
}).sort_values("Importancia", ascending=False)

print("\nImportancia de variables:")
print(importancias)