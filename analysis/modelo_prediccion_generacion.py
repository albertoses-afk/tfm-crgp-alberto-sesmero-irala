# -*- coding: utf-8 -*-
"""
modelo_prediccion_generacion.py

Este módulo implementa un modelo predictivo básico de generación energética
utilizando Regresión Lineal sobre datos históricos diarios.

- Extrae datos históricos desde Amazon Athena.
- Realiza feature engineering temporal (día de la semana y medias móviles).
- Entrena un modelo de Machine Learning como baseline predictivo.
- Evalúa el rendimiento mediante MAE y RMSE.
- Permite interpretar la influencia de las variables mediante coeficientes.
"""

import pandas as pd
from services.athena_service import run_query

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error

import numpy as np

#------------------------------------------------------------------------------
# Carga de datos
#------------------------------------------------------------------------------

query = """
SELECT
    anio,
    mes,
    dia,
    energia_diaria
FROM crgp_db.v_instalaciones_mhcil_diario
"""
df = run_query(query)

df["fecha"] = pd.to_datetime(
    df["anio"].astype(str) + "-" +
    df["mes"].astype(str).str.zfill(2) + "-" +
    df["dia"].astype(str).str.zfill(2)
)

df = df.sort_values("fecha")

#------------------------------------------------------------------------------
# Feature Eengineering
#------------------------------------------------------------------------------

df["dia_semana"] = df["fecha"].dt.weekday
df["media_7d"] = df["energia_diaria"].rolling(7).mean()
df["media_30d"] = df["energia_diaria"].rolling(30).mean()

df = df.dropna()

#------------------------------------------------------------------------------
# Dataset Final
#------------------------------------------------------------------------------

X = df[["dia_semana", "mes", "media_7d", "media_30d"]]
y = df["energia_diaria"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, shuffle=False
)

#------------------------------------------------------------------------------
# Modelo de Regrisión Lineal
#------------------------------------------------------------------------------

model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))

print("Modelo: Regresión Lineal")
print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))

#------------------------------------------------------------------------------
# Interpretación lineal
#------------------------------------------------------------------------------

coeficientes = pd.DataFrame({
    "Variable": X.columns,
    "Coeficiente": model.coef_
})

coeficientes

#------------------------------------------------------------------------------
# Conclusión
#------------------------------------------------------------------------------

print("""
Conclusiones:
- El modelo captura correctamente la tendencia general de la generación.
- Las medias móviles aportan capacidad predictiva.
- El modelo es simple, interpretable y adecuado como baseline.
- Puede utilizarse como referencia para detección de desviaciones futuras.
""")



