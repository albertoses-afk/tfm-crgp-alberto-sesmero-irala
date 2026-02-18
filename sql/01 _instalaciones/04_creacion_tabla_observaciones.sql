CREATE TABLE IF NOT EXISTS crgp_db.instalaciones_observaciones (
    cod_cil STRING,
    fecha_observacion TIMESTAMP,
    usuario STRING,
    observacion STRING
)
LOCATION 's3://crgp-tfm-data/instalaciones_observaciones/'
TBLPROPERTIES (
    'table_type' = 'ICEBERG',
    'format' = 'PARQUET'
);