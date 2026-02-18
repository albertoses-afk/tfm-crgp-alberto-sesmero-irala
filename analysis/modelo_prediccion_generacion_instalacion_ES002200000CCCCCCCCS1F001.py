# -*- coding: utf-8 -*-

"""
Modelo predictivo avanzado de generación energética diaria
(Random Forest) con validación temporal y visualización mejorada.
"""

import sys
import os

PROJECT_ROOT = os.path.abspath("..")
if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from services.athena_service import run_query
from sklearn.model_selection import TimeSeriesSplit
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression


# -----------------------------------------------------------------------------
# 1. Carga de datos filtrada por instalación
# -----------------------------------------------------------------------------

CIL_OBJETIVO = "ES002200000CCCCCCCCS1F001"

query = f"""
SELECT anio, mes, dia, energia_diaria
FROM crgp_db.v_instalaciones_mhcil_diario
WHERE cod_cil = '{CIL_OBJETIVO}'
ORDER BY anio, mes, dia
"""

df = run_query(query)

df["fecha"] = pd.to_datetime(
    df["anio"].astype(str) + "-" +
    df["mes"].astype(str).str.zfill(2) + "-" +
    df["dia"].astype(str).str.zfill(2)
)

df = df.sort_values("fecha")


# -----------------------------------------------------------------------------
# 2. Feature engineering
# -----------------------------------------------------------------------------

df["dia_semana"] = df["fecha"].dt.weekday
df["mes"] = df["fecha"].dt.month
df["dia_anio"] = df["fecha"].dt.dayofyear

df["lag_1"] = df["energia_diaria"].shift(1)
df["lag_7"] = df["energia_diaria"].shift(7)

df["media_7d"] = df["energia_diaria"].rolling(7).mean()

df = df.dropna()


# -----------------------------------------------------------------------------
# 3. Dataset final
# -----------------------------------------------------------------------------

features = [
    "dia_semana",
    "mes",
    "dia_anio",
    "lag_1",
    "lag_7",
    "media_7d",
]

X = df[features]
y = df["energia_diaria"]


# -----------------------------------------------------------------------------
# 4. Validación final
# -----------------------------------------------------------------------------

tscv = TimeSeriesSplit(n_splits=5)

rf_model = RandomForestRegressor(
    n_estimators=200,
    max_depth=10,
    random_state=42
)

mae_scores = []
rmse_scores = []
mape_scores = []

for train_index, test_index in tscv.split(X):

    X_train, X_test = X.iloc[train_index], X.iloc[test_index]
    y_train, y_test = y.iloc[train_index], y.iloc[test_index]

    rf_model.fit(X_train, y_train)
    y_pred = rf_model.predict(X_test)

    mae_scores.append(mean_absolute_error(y_test, y_pred))
    rmse_scores.append(np.sqrt(mean_squared_error(y_test, y_pred)))

    # Protección contra división por cero
    mask = y_test != 0
    mape_scores.append(
        np.mean(np.abs((y_test[mask] - y_pred[mask]) / y_test[mask])) * 100
    )

print("Modelo: Random Forest")
print("MAE medio:", round(np.mean(mae_scores), 2))
print("RMSE medio:", round(np.mean(rmse_scores), 2))
print("MAPE medio:", round(np.mean(mape_scores), 2), "%")


# -----------------------------------------------------------------------------
# 5. Comparación con Baseline
# -----------------------------------------------------------------------------

lr_model = LinearRegression()
lr_model.fit(X, y)
y_pred_lr = lr_model.predict(X)

mae_lr = mean_absolute_error(y, y_pred_lr)
rmse_lr = np.sqrt(mean_squared_error(y, y_pred_lr))

mask = y != 0
mape_lr = np.mean(np.abs((y[mask] - y_pred_lr[mask]) / y[mask])) * 100

print("\nBaseline - Regresión Lineal")
print("MAE:", round(mae_lr, 2))
print("RMSE:", round(rmse_lr, 2))
print("MAPE:", round(mape_lr, 2), "%")


# -----------------------------------------------------------------------------
# 6. Importancia de variables
# -----------------------------------------------------------------------------

rf_model.fit(X, y)

importancias = pd.DataFrame({
    "Variable": features,
    "Importancia": rf_model.feature_importances_
}).sort_values("Importancia", ascending=False)

print("\nImportancia de variables:")
print(importancias)


# -----------------------------------------------------------------------------
# 7. Entrenamiento final
# -----------------------------------------------------------------------------
# NOTA:
# Las métricas anteriores (TimeSeriesSplit) representan la capacidad real de
# generalización del modelo.
# Las métricas calculadas a continuación corresponden a evaluación sobre el
# mismo dataset de entrenamiento (in-sample).

df["prediccion_rf"] = rf_model.predict(X)

mae_final = mean_absolute_error(y, df["prediccion_rf"])
rmse_final = np.sqrt(mean_squared_error(y, df["prediccion_rf"]))

mask = y != 0
mape_final = np.mean(
    np.abs((y[mask] - df["prediccion_rf"][mask]) / y[mask])
) * 100

print("\nModelo final entrenado sobre todo el dataset")
print("MAE final:", round(mae_final, 2))
print("RMSE final:", round(rmse_final, 2))
print("MAPE final:", round(mape_final, 2), "%")


# -----------------------------------------------------------------------------
# 8. Gráfico Generación real vs predicción
# -----------------------------------------------------------------------------

df_plot = df.tail(30)

plt.figure(figsize=(14,6))

plt.plot(df_plot["fecha"],
         df_plot["energia_diaria"],
         label="Energía Real",
         linewidth=2)

plt.plot(df_plot["fecha"],
         df_plot["prediccion_rf"],
         linestyle="--",
         linewidth=2,
         label="Predicción Random Forest")

plt.title(
    f"Generación real vs predicción - {CIL_OBJETIVO}\n"
    f"MAE: {round(mae_final,2)} | RMSE: {round(rmse_final,2)} | "
    f"MAPE: {round(mape_final,2)}%"
)

plt.xlabel("Fecha")
plt.ylabel("Energía diaria")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# -----------------------------------------------------------------------------
# 9. Gráfico de error absoluto
# -----------------------------------------------------------------------------

df_plot["error_abs"] = np.abs(
    df_plot["energia_diaria"] - df_plot["prediccion_rf"]
)

plt.figure(figsize=(14,4))
plt.plot(df_plot["fecha"], df_plot["error_abs"])
plt.title("Error absoluto diario")
plt.xlabel("Fecha")
plt.ylabel("Error absoluto")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# -----------------------------------------------------------------------------
# 10. Feature importance gráfica
# -----------------------------------------------------------------------------

plt.figure(figsize=(8,5))
plt.barh(importancias["Variable"], importancias["Importancia"])
plt.gca().invert_yaxis()
plt.title("Importancia de variables - Random Forest")
plt.tight_layout()
plt.show()
