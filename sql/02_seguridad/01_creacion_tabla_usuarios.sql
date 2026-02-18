CREATE TABLE IF NOT EXISTS crgp_db.usuarios_app (
    username STRING,
    password_hash STRING,
    rol STRING,
    activo BOOLEAN,
    fecha_creacion TIMESTAMP,
    creado_por STRING
)
LOCATION 's3://crgp-tfm-data/usuarios_app/'
TBLPROPERTIES (
  'table_type'='ICEBERG',
  'format'='PARQUET'
);