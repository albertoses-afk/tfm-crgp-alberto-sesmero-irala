# -*- coding: utf-8 -*-

# Importación de librerías
from pyathena import connect
import pandas as pd


def run_query(query: str) -> pd.DataFrame:
    """
    Ejecuta una consulta SQL en Amazon Athena y devuelve
    el resultado como un DataFrame de pandas.

    :param query: Consulta SQL válida para Athena.
    :return: DataFrame con los resultados de la consulta.
    """    
    # Creación de conexión a Athena
    conn = connect(
        s3_staging_dir="s3://crgp-tfm-data/athena-results/",
        region_name="eu-west-1",
        schema_name="crgp_db"
    )    
    # Ejecución de consulta
    return pd.read_sql(query, conn)
