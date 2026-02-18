CREATE EXTERNAL TABLE crgp_db.mcilqh_staging (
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
  load_date string,
  comercializadora int,
  from_manual_file boolean,
  year int,
  month int,
  day int,
  emisor string,
  cod_emisor int
)
ROW FORMAT SERDE 'org.apache.hadoop.hive.serde2.OpenCSVSerde'
WITH SERDEPROPERTIES (
  'separatorChar' = ';',
  'quoteChar' = '"',
  'escapeChar' = '\\'
)
LOCATION 's3://crgp-tfm-data/medidas/mcilqh/'
TBLPROPERTIES (
  'skip.header.line.count' = '1'
);