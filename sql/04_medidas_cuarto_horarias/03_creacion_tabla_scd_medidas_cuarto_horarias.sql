CREATE TABLE crgp_db.medidas_cuarto_horarias (
  cil string,
  anio int,
  mes int,
  dia int,
  hora int,
  min int,
  flg_ver_inv int,
  energia_ae double,
  energia_ai double,
  energia_reactiva_c1 double,
  energia_reactiva_c2 double,
  energia_reactiva_c3 double,
  energia_reactiva_c4 double,
  flg_tipo_medida string,
  filepath string,
  name_file string,
  year_file int,
  month_file int,
  version_file int,
  publication_date string,
  load_date timestamp,
  comercializadora int,
  from_manual_file boolean,
  year int,
  month int,
  day int,
  emisor string,
  cod_emisor int
)
LOCATION 's3://crgp-tfm-data/iceberg/medidas_cuarto_horarias/'
TBLPROPERTIES (
  'table_type'='ICEBERG',
  'format'='PARQUET'
);