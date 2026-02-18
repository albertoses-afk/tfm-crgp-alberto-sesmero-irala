INSERT INTO crgp_db.instalaciones_scd
SELECT
    s.cod_central,
    s.cod_cil,
    s.nombre_central,
    s.cod_tit_inst,
    s.numero_contrato,
    s.titular,
    s.cif,
    s.codigo_sap,
    s.cod_pr_central,

    s.municipio,
    s.estacion_asociada,
    s.cod_ine,
    s.zona_climatica,

    CAST(date_parse(split_part(NULLIF(s.fecha_inicio_titular, ''), ' ', 1), '%d/%m/%Y') AS DATE),
    CAST(date_parse(split_part(NULLIF(s.fecha_fin_titular, ''), ' ', 1), '%d/%m/%Y') AS DATE),
    CAST(date_parse(split_part(NULLIF(s.fecha_inicio_representacion, ''), ' ', 1), '%d/%m/%Y') AS DATE),
    CAST(date_parse(split_part(NULLIF(s.fecha_fin_representacion, ''), ' ', 1), '%d/%m/%Y') AS DATE),
    CAST(date_parse(split_part(NULLIF(s.fecha_acta_pmarcha, ''), ' ', 1), '%d/%m/%Y') AS DATE),

    s.up1,
    CAST(date_parse(split_part(NULLIF(s.fecha_inicio_up1, ''), ' ', 1), '%d/%m/%Y') AS DATE),
    CAST(date_parse(split_part(NULLIF(s.fecha_fin_up1, ''), ' ', 1), '%d/%m/%Y') AS DATE),
    s.up2,
    CAST(date_parse(split_part(NULLIF(s.fecha_inicio_up2, ''), ' ', 1), '%d/%m/%Y') AS DATE),
    CAST(date_parse(split_part(NULLIF(s.fecha_fin_up2, ''), ' ', 1), '%d/%m/%Y') AS DATE),
    s.up3,
    CAST(date_parse(split_part(NULLIF(s.fecha_inicio_up3, ''), ' ', 1), '%d/%m/%Y') AS DATE),
    CAST(date_parse(split_part(NULLIF(s.fecha_fin_up3, ''), ' ', 1), '%d/%m/%Y') AS DATE),

    s.cod_tipo_instalacion,
    CAST(date_parse(split_part(NULLIF(s.fecha_inicio_servicios_ajuste, ''), ' ', 1), '%d/%m/%Y') AS DATE),

    CASE WHEN upper(s.scdsv_ps3) IN ('SI','SÍ','TRUE','1','VERDADERO') THEN true ELSE false END,
    CASE WHEN upper(s.fijo) IN ('SI','SÍ','TRUE','1','VERDADERO') THEN true ELSE false END,
    CASE WHEN upper(s.sin_servicio_ajuste) IN ('SI','SÍ','TRUE','1','VERDADERO') THEN true ELSE false END,

    CASE WHEN upper(s.regimen_retributivo_especifico) IN ('SI','SÍ','TRUE','1','VERDADERO') THEN true ELSE false END,
    s.codigo_it,
    CAST(date_parse(split_part(NULLIF(s.fecha_aplicacion_prefo, ''), ' ', 1), '%d/%m/%Y') AS DATE),
    CAST(date_parse(split_part(NULLIF(s.fecha_inicio_reg_retributivo, ''), ' ', 1), '%d/%m/%Y') AS DATE),

    s.cod_representante,
    s.cod_distribuidora,
    s.tipo_punto,

    CAST(NULLIF(replace(s.potencia_fase, ',', '.'), '') AS DOUBLE),
    CAST(NULLIF(replace(s.potencia_pico, ',', '.'), '') AS DOUBLE),

    s.pf,
    CAST(date_parse(split_part(NULLIF(s.fecha_inicio_pf, ''), ' ', 1), '%d/%m/%Y') AS DATE),
    CAST(NULLIF(replace(s.coef_perdidas, ',', '.'), '') AS DOUBLE),

    s.subtecnologia_1,
    CAST(NULLIF(replace(s.porcentaje_s1, ',', '.'), '') AS DOUBLE),
    s.subtecnologia_2,
    CAST(NULLIF(replace(s.porcentaje_s2, ',', '.'), '') AS DOUBLE),
    s.subtecnologia_3,
    CAST(NULLIF(replace(s.porcentaje_s3, ',', '.'), '') AS DOUBLE),

    s.ip_num_telefono,
    s.direccion_enlace,
    s.direccion_pm,
    s.clave,

    CASE WHEN upper(s.contrato) IN ('SI','SÍ','TRUE','1','VERDADERO') THEN true ELSE false END,
    CASE WHEN upper(s.acuerdo) IN ('SI','SÍ','TRUE','1','VERDADERO') THEN true ELSE false END,
    CASE WHEN upper(s.vigente) IN ('SI','SÍ','TRUE','1','VERDADERO') THEN true ELSE false END,
    CASE WHEN upper(s.cambio_titularidad) IN ('SI','SÍ','TRUE','1','VERDADERO') THEN true ELSE false END,
    CASE WHEN upper(s.subrogacion) IN ('SI','SÍ','TRUE','1','VERDADERO') THEN true ELSE false END,
    CAST(date_parse(split_part(NULLIF(s.fecha_subrogacion, ''), ' ', 1), '%d/%m/%Y') AS DATE),

    s.cod_ministerio,
    s.cod_autonomico,
    CASE WHEN upper(s.raipre) IN ('SI','SÍ','TRUE','1','VERDADERO') THEN true ELSE false END,
    CASE WHEN upper(s.prefo) IN ('SI','SÍ','TRUE','1','VERDADERO') THEN true ELSE false END,
    CASE WHEN upper(s.rpm) IN ('SI','SÍ','TRUE','1','VERDADERO') THEN true ELSE false END,
    CASE WHEN upper(s.cert_cil) IN ('SI','SÍ','TRUE','1','VERDADERO') THEN true ELSE false END,
    CASE WHEN upper(s.apm) IN ('SI','SÍ','TRUE','1','VERDADERO') THEN true ELSE false END,
    CASE WHEN upper(s.co_venta) IN ('SI','SÍ','TRUE','1','VERDADERO') THEN true ELSE false END,

    CASE WHEN upper(s.datos_contacto) IN ('SI','SÍ','TRUE','1','VERDADERO') THEN true ELSE false END,
    CASE WHEN upper(s.doc_ccc) IN ('SI','SÍ','TRUE','1','VERDADERO') THEN true ELSE false END,
    CASE WHEN upper(s.centro_control) IN ('SI','SÍ','TRUE','1','VERDADERO') THEN true ELSE false END,

    s.poliza_suministro,
    CAST(NULLIF(replace(s.potencia_poliza_suministro, ',', '.'), '') AS DOUBLE),

    CASE WHEN upper(s.autoconsumo) IN ('SI','SÍ','TRUE','1','VERDADERO') THEN true ELSE false END,
    s.tipo_autoconsumo,
    s.num_registro,
    CASE WHEN upper(s.activa_en_sicilia) IN ('SI','SÍ','TRUE','1','VERDADERO') THEN true ELSE false END,

    s.cod_agrup,
    CAST(NULLIF(replace(s.pot_agrup, ',', '.'), '') AS DOUBLE),
    CAST(date_parse(split_part(NULLIF(s.f_alta_agrup, ''), ' ', 1), '%d/%m/%Y') AS DATE),
    CAST(date_parse(split_part(NULLIF(s.f_baja_agrup, ''), ' ', 1), '%d/%m/%Y') AS DATE),

    s.num_exp_reg,
    s.poliza_peaje_generacion,
    CASE WHEN upper(s.peaje_historico) IN ('SI','SÍ','TRUE','1','VERDADERO') THEN true ELSE false END,
    CASE WHEN upper(s.peaje) IN ('SI','SÍ','TRUE','1','VERDADERO') THEN true ELSE false END,
    CASE WHEN upper(s.peaje_edl) IN ('SI','SÍ','TRUE','1','VERDADERO') THEN true ELSE false END,
    s.propiedad_contador,
    CASE WHEN upper(s.autorizacion_peajes) IN ('SI','SÍ','TRUE','1','VERDADERO') THEN true ELSE false END,
    s.observaciones,
    CAST(date_parse(split_part(NULLIF(s.fecha_alta_registro, ''), ' ', 1), '%d/%m/%Y') AS DATE),
    CAST(NULLIF(replace(s.potencia_inversor, ',', '.'), '') AS DOUBLE),

    s.pm1,
    s.pm2,

    CASE 
        WHEN s.fecha_fin_titular IS NULL OR s.fecha_fin_titular = '' 
        THEN 'ACTIVA'
        ELSE 'BAJA'
    END AS estado_instalacion,
    
    CAST(date_parse(split_part(s.fecha_inicio_titular, ' ', 1), '%d/%m/%Y') AS TIMESTAMP) AS vigencia_desde,
    
    CASE 
        WHEN s.fecha_fin_titular IS NULL OR s.fecha_fin_titular = '' 
        THEN NULL
        ELSE CAST(date_parse(split_part(s.fecha_fin_titular, ' ', 1), '%d/%m/%Y') AS TIMESTAMP)
    END AS vigencia_hasta,
    
    CASE 
        WHEN s.fecha_fin_titular IS NULL OR s.fecha_fin_titular = '' 
        THEN true
        ELSE false
    END AS es_actual,
    
    'carga_inicial' AS usuario_creacion,
    current_timestamp AS fecha_creacion,
    'carga_inicial' AS usuario_modificacion,
    current_timestamp AS fecha_modificacion

FROM crgp_db.stg_instalaciones_access s;