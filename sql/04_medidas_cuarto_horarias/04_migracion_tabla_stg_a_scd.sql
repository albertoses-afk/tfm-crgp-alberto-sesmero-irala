INSERT INTO crgp_db.medidas_cuarto_horarias
SELECT
  cil,
  anio,
  mes,
  dia,
  hora,
  min,
  flg_ver_inv,
  energia_ae,
  energia_ai,
  energia_reactiva_c1,
  energia_reactiva_c2,
  energia_reactiva_c3,
  energia_reactiva_c4,
  flg_tipo_medida,
  filepath,
  name_file,
  year_file,
  month_file,
  version_file,
  publication_date,
  CAST(load_date AS TIMESTAMP),
  comercializadora,
  from_manual_file,
  year,
  month,
  day,
  emisor,
  cod_emisor
FROM crgp_db.mcilqh_staging
WHERE year = {year}
AND month = {month};
