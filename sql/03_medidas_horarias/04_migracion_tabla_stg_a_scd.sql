INSERT INTO crgp_db.medidas_horarias
SELECT
  cil,
  anio,
  mes,
  dia,
  hora,
  flg_ver_inv,
  energia_activa,
  energia_reactiva_c2,
  energia_reactiva_c3,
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
FROM crgp_db.mhcil_staging
WHERE year = {year}
AND month = {month};