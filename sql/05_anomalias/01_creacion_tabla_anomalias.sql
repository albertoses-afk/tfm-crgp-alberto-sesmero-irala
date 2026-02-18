CREATE EXTERNAL TABLE IF NOT EXISTS crgp_db.anomalias_generacion_horaria (
    cil STRING,
    fecha DATE,
    hora INT,
    energia_horaria DOUBLE,
    media_historica DOUBLE,
    std_historica DOUBLE,
    z_score DOUBLE,
    flag_anomalia BOOLEAN,
    tipo_anomalia STRING,
    modelo_version STRING,
    fecha_proceso TIMESTAMP
)
PARTITIONED BY (year INT, month INT)
STORED AS PARQUET
LOCATION 's3://crgp-tfm-data/anomalias/';