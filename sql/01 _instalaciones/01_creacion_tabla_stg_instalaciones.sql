CREATE EXTERNAL TABLE IF NOT EXISTS crgp_db.stg_instalaciones_access (
    cod_central STRING,
    cod_cil STRING,
    nombre_central STRING,
    cod_tit_inst STRING,
    numero_contrato STRING,
    titular STRING,
    cif STRING,
    codigo_sap STRING,
    cod_pr_central STRING,

    municipio STRING,
    estacion_asociada STRING,
    cod_ine STRING,
    zona_climatica STRING,
    
    fecha_inicio_titular STRING,
    fecha_fin_titular STRING,
    fecha_inicio_representacion STRING,
    fecha_fin_representacion STRING,
    fecha_acta_pmarcha STRING,

    up1 STRING,
    fecha_inicio_up1 STRING,
    fecha_fin_up1 STRING,
    up2 STRING,
    fecha_inicio_up2 STRING,
    fecha_fin_up2 STRING,
    up3 STRING,
    fecha_inicio_up3 STRING,
    fecha_fin_up3 STRING,

    cod_tipo_instalacion STRING,
    fecha_inicio_servicios_ajuste STRING,
    scdsv_ps3 STRING,
    fijo STRING,
    sin_servicio_ajuste STRING,
    
    regimen_retributivo_especifico STRING,
    codigo_it STRING,
    fecha_aplicacion_prefo STRING,
    fecha_inicio_reg_retributivo STRING,
    
    cod_representante STRING,
    cod_distribuidora STRING,
    tipo_punto STRING,

    potencia_fase STRING,
    potencia_pico STRING,

    pf STRING,
    fecha_inicio_pf STRING,
    coef_perdidas STRING,
    
    subtecnologia_1 STRING,
    porcentaje_s1 STRING,
    subtecnologia_2 STRING,
    porcentaje_s2 STRING,
    subtecnologia_3 STRING,
    porcentaje_s3 STRING,

    ip_num_telefono STRING,
    direccion_enlace STRING,
    direccion_pm STRING,
    clave STRING,

    contrato STRING,
    acuerdo STRING,
    vigente STRING,
    cambio_titularidad STRING,
    subrogacion STRING,
    fecha_subrogacion STRING,

    cod_ministerio STRING,
    cod_autonomico STRING,
    raipre STRING,
    prefo STRING,
    rpm STRING,
    cert_cil STRING,
    apm STRING,
    co_venta STRING,

    datos_contacto STRING,
    doc_ccc STRING,
    centro_control STRING,

    poliza_suministro STRING,
    potencia_poliza_suministro STRING,

    autoconsumo STRING,
    tipo_autoconsumo STRING,
    num_registro STRING,
    activa_en_sicilia STRING,

    cod_agrup STRING,
    pot_agrup STRING,
    f_alta_agrup STRING,
    f_baja_agrup STRING,
    
    num_exp_reg STRING,
    poliza_peaje_generacion STRING,
    peaje_historico STRING,
    peaje STRING,
    peaje_edl STRING,
    propiedad_contador STRING,
    autorizacion_peajes STRING,
    observaciones STRING,
    fecha_alta_registro STRING,
    potencia_inversor STRING,

    pm1 STRING,
    pm2 STRING

)
ROW FORMAT SERDE 'org.apache.hadoop.hive.serde2.OpenCSVSerde'
WITH SERDEPROPERTIES (
  'separatorChar'=';',
  'quoteChar'='"',
  'escapeChar'='\\'
)
LOCATION 's3://crgp-tfm-data/raw/instalaciones/'
TBLPROPERTIES ('skip.header.line.count'='0');