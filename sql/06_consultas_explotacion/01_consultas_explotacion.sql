-- Pruebas de que el pipeline funciona y los datos sirven para análisis, BI y modelización

-- Instalaciones actualmente activas
SELECT *
FROM crgp_db.instalaciones_scd
WHERE es_actual = true
  AND estado_instalacion = 'ACTIVA';
  
-- Histórico completo de una instalación
SELECT
    cod_cil,
    titular,
    estado_instalacion,
    vigencia_desde,
    vigencia_hasta
FROM crgp_db.instalaciones_scd
WHERE cod_cil = 'ES002200000CCCCCCCCS1F001'
ORDER BY vigencia_desde;

-- Instalaciones activas en un periodo concreto
SELECT *
FROM crgp_db.instalaciones_scd
WHERE estado_instalacion = 'ACTIVA'
  AND vigencia_desde <= DATE '2024-01-01'
  AND (vigencia_hasta IS NULL OR vigencia_hasta >= DATE '2024-12-31');
  
-- Relación instalaciones con medidas horarias
SELECT
    i.cod_cil,
    i.municipio,
    m.anio,
    m.mes,
    SUM(m.energia_activa) AS energia_total
FROM crgp_db.instalaciones_scd i
JOIN crgp_db.medidas_horarias m
  ON i.cod_cil = m.cil
WHERE i.es_actual = true
GROUP BY 1,2,3,4;

-- KPI: Energía media por instalación activa
SELECT
    AVG(energia_total) AS energia_media
FROM (
    SELECT
        m.cil,
        SUM(m.energia_activa) AS energia_total
    FROM crgp_db.medidas_horarias m
    GROUP BY m.cil
);
  