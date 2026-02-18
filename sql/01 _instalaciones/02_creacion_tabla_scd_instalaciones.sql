CREATE TABLE IF NOT EXISTS crgp_db.instalaciones_scd (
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

    fecha_inicio_titular DATE,
    fecha_fin_titular DATE,
    fecha_inicio_representacion DATE,
    fecha_fin_representacion DATE,
    fecha_acta_pmarcha DATE,
    
    up1 STRING,
    fecha_inicio_up1 DATE,
    fecha_fin_up1 DATE,
    up2 STRING,
    fecha_inicio_up2 DATE,
    fecha_fin_up2 DATE,
    up3 STRING,
    fecha_inicio_up3 DATE,
    fecha_fin_up3 DATE,
    
    cod_tipo_instalacion STRING,
    fecha_inicio_servicios_ajuste DATE,
    scdsv_ps3 BOOLEAN,
    fijo BOOLEAN,
    sin_servicio_ajuste BOOLEAN,
    
    regimen_retributivo_especifico BOOLEAN,
    codigo_it STRING,
    fecha_aplicacion_prefo DATE,
    fecha_inicio_reg_retributivo DATE,
    
    cod_representante STRING,
    cod_distribuidora STRING,
    tipo_punto STRING,
    
    potencia_fase DOUBLE,
    potencia_pico DOUBLE,
    
    pf STRING,
    fecha_inicio_pf DATE,
    coef_perdidas DOUBLE,
    
    subtecnologia_1 STRING,
    porcentaje_s1 DOUBLE,
    subtecnologia_2 STRING,
    porcentaje_s2 DOUBLE,
    subtecnologia_3 STRING,
    porcentaje_s3 DOUBLE,
    
    ip_num_telefono STRING,
    direccion_enlace STRING,
    direccion_pm STRING,
    clave STRING,
    
    contrato BOOLEAN,
    acuerdo BOOLEAN,
    vigente BOOLEAN,
    cambio_titularidad BOOLEAN,
    subrogacion BOOLEAN,
    fecha_subrogacion DATE,
    
    cod_ministerio STRING,
    cod_autonomico STRING,
    raipre BOOLEAN,
    prefo BOOLEAN,
    rpm BOOLEAN,
    cert_cil BOOLEAN,
    apm BOOLEAN,
    co_venta BOOLEAN,
    
    datos_contacto BOOLEAN,
    doc_ccc BOOLEAN,
    centro_control BOOLEAN,
    
    poliza_suministro STRING,
    potencia_poliza_suministro DOUBLE,
    
    autoconsumo BOOLEAN,
    tipo_autoconsumo STRING,
    num_registro STRING,
    activa_en_sicilia BOOLEAN,
    
    cod_agrup STRING,
    pot_agrup DOUBLE,
    f_alta_agrup DATE,
    f_baja_agrup DATE,
    
    num_exp_reg STRING,
    poliza_peaje_generacion STRING,
    peaje_historico BOOLEAN,
    peaje BOOLEAN,
    peaje_edl BOOLEAN,
    propiedad_contador STRING,
    autorizacion_peajes BOOLEAN,
    observaciones STRING,
    fecha_alta_registro DATE,
    potencia_inversor DOUBLE,
    
    pm1 STRING,
    pm2 STRING,
    
    estado_instalacion STRING,
    vigencia_desde TIMESTAMP,
    vigencia_hasta TIMESTAMP,
    es_actual BOOLEAN,
    usuario_creacion STRING,
    fecha_creacion TIMESTAMP,
    usuario_modificacion STRING,
    fecha_modificacion TIMESTAMP
)
LOCATION 's3://crgp-tfm-data/instalaciones_scd/'
TBLPROPERTIES (
    'table_type' = 'ICEBERG',
    'format' = 'PARQUET'
);