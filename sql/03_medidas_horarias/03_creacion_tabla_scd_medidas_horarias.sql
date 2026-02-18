CREATE TABLE crgp_db.medidas_horarias (
  cil string,
  anio int,
  mes int,
  dia int,
  hora int,
  flg_ver_inv int,
  energia_activa double,
  energia_reactiva_c2 double,
  energia_reactiva_c3 double,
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
LOCATION 's3://crgp-tfm-data/iceberg/medidas_horarias/'
TBLPROPERTIES (
  'table_type'='ICEBERG',
  'format'='PARQUET'
);
