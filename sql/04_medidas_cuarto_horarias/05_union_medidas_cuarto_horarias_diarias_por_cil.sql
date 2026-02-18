CREATE OR REPLACE VIEW crgp_db.v_instalaciones_mcilqh_diario AS
SELECT
  i.cod_central,
  i.cod_cil,
  i.nombre_central,
  m.anio,
  m.mes,
  m.dia,
  SUM(m.energia_ae) AS energia_diaria
FROM crgp_db.instalaciones i
JOIN crgp_db.medidas_cuarto_horarias m
  ON i.cod_cil = m.cil
GROUP BY
  i.cod_central,
  i.cod_cil,
  i.nombre_central,
  m.anio,
  m.mes,
  m.dia;