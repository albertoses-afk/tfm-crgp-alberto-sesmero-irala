# -*- coding: utf-8 -*-
import streamlit as st
from datetime import datetime


def mostrar_formulario_instalacion(inst, modo="edicion"):
    """
    Muestra el formulario completo de instalación.
    
    Parámetros:
        inst: registro (row) de la instalación
        modo: "edicion" o "consulta"
    """

    solo_lectura = modo == "consulta"
    col_central, col_titular, col_vigencia = st.columns(3)
    with col_central:
        # ---------------------------------------------------------------------
        # CENTRAL
        # ---------------------------------------------------------------------
        st.subheader("🟦 CENTRAL")
    
        col1, col2 = st.columns(2)
        with col1:
            nombre_central = st.text_input("Central", inst["nombre_central"], disabled=True)
            cod_cil = st.text_input("CIL", inst["cod_cil"], disabled=True)
            municipio = st.text_input("Municipio", inst["municipio"], disabled=solo_lectura)
            cod_central = st.text_input("Cod Central", inst["cod_central"], disabled=solo_lectura)       
        
        with col2:
            fecha_acta_pmarcha = st.date_input("Fecha APM", inst["fecha_acta_pmarcha"], disabled=solo_lectura)
            cod_pr_central = st.text_input("Cod Prov", inst["cod_pr_central"], disabled=solo_lectura)
            numero_contrato = st.text_input("Número contrato", inst["numero_contrato"], disabled=solo_lectura)
            
            
    
    with col_titular:
        # ---------------------------------------------------------------------
        # TITULAR
        # ---------------------------------------------------------------------
        st.subheader("👤 Titular instalación")
    
        col1, col2 = st.columns(2)
        with col1:
            titular = st.text_input("Titular", inst["titular"], disabled=solo_lectura)
            codigo_sap = st.text_input("Código SAP", inst["codigo_sap"], disabled=solo_lectura)
            fecha_inicio_titular = st.date_input("Fecha inicio titular", inst["fecha_inicio_titular"], disabled=solo_lectura)
        
        with col2:
            cif = st.text_input("CIF", inst["cif"], disabled=solo_lectura)
            cod_tit_inst = st.text_input("Cod Tit Inst", inst["cod_tit_inst"], disabled=solo_lectura)
            fecha_fin_titular = st.date_input("Fecha fin titular", inst["fecha_fin_titular"], disabled=solo_lectura)

    with col_vigencia:
        # ---------------------------------------------------------------------
        # VIGENCIA
        # ---------------------------------------------------------------------
        st.subheader("✔️ Estado Instalación")
        
        estado_activo = st.checkbox("Instalación activa", inst["es_actual"], disabled=solo_lectura)
        
        nueva_vigencia_desde = None
        if estado_activo and inst["estado_instalacion"] != "ACTIVA":
            nueva_vigencia_desde = st.date_input(
                "Nueva fecha vigencia desde",
                datetime.today(), disabled=solo_lectura
            )

    col_cuerpo1, col_cuerpo2, col_cuerpo3, col_cuerpo4 = st.columns(4)
    with col_cuerpo1:
        # ---------------------------------------------------------------------
        # UNIDADES PROGRAMACIÓN
        # ---------------------------------------------------------------------
        st.subheader("⚡ Unidades de Programación")
    
        col1, col2, col3 = st.columns(3)
        with col1:
            up1 = st.text_input("UP1", inst["up1"], disabled=solo_lectura)
            fecha_inicio_up1 = st.date_input("Fecha inicio UP1", inst["fecha_inicio_up1"], disabled=solo_lectura)
            fecha_fin_up1 = st.date_input("Fecha fin UP1", inst["fecha_fin_up1"], disabled=solo_lectura)
        with col2:
            up2 = st.text_input("UP2", inst["up2"], disabled=solo_lectura)
            fecha_inicio_up2 = st.date_input("Fecha inicio UP2", inst["fecha_inicio_up2"], disabled=solo_lectura)
            fecha_fin_up2 = st.date_input("Fecha fin UP2", inst["fecha_fin_up2"], disabled=solo_lectura)
        with col3:
            up3 = st.text_input("UP3", inst["up3"], disabled=solo_lectura)
            fecha_inicio_up3 = st.date_input("Fecha inicio UP3", inst["fecha_inicio_up3"], disabled=solo_lectura)
            fecha_fin_up3 = st.date_input("Fecha fin UP3", inst["fecha_fin_up3"], disabled=solo_lectura)
    
        # ---------------------------------------------------------------------
        # DATOS TÉCNICOS
        # ---------------------------------------------------------------------
        st.subheader("🔋 Datos técnicos")
    
        col1, col2 = st.columns(2)
        with col1:
            pf = st.text_input("PF", inst["pf"])
            fecha_inicio_pf = st.date_input("Fecha inicio PF", inst["fecha_inicio_pf"], disabled=solo_lectura)
            pm1 = st.text_input("PM1", inst["pm1"], disabled=solo_lectura)
            potencia_fase = st.number_input("Potencia Fase", value=float(inst["potencia_fase"] or 0), disabled=solo_lectura)
            potencia_pico = st.number_input("Potencia Pico", value=float(inst["potencia_pico"] or 0), disabled=solo_lectura)
        
        with col2:
            pm2 = st.text_input("PM2", inst["pm2"], disabled=solo_lectura)
            potencia_inversor = st.number_input("Potencia Inversor", value=float(inst["potencia_inversor"] or 0), disabled=solo_lectura)
            tipo_punto = st.text_input("Tipo de Punto", inst["tipo_punto"], disabled=solo_lectura)
            coef_perdidas = st.number_input("Coef pérdidas", value=float(inst["coef_perdidas"] or 0), disabled=solo_lectura)
    
        # ---------------------------------------------------------------------
        # DATOS TELEMEDIDA
        # ---------------------------------------------------------------------
    
        st.subheader("🟦 DATOS TELEMEDIDA")
        
        col1, col2 = st.columns(2)
        with col1:
            ip_num_telefono = st.text_input("IP nº teléfono", inst["ip_num_telefono"], disabled=solo_lectura)
            direccion_pm = st.text_input("Dirección PM", inst["direccion_pm"], disabled=solo_lectura)
        
        with col2:
            direccion_enlace = st.text_input("Dirección enlace", inst["direccion_enlace"], disabled=solo_lectura)
            clave = st.text_input("Clave", inst["clave"], disabled=solo_lectura)
    
    with col_cuerpo2:
        # ---------------------------------------------------------------------
        # SERVICIOS DE AJUSTE
        # ---------------------------------------------------------------------
        st.subheader("🛠 Servicios de Ajuste")
    
        col1, col2 = st.columns(2)
        with col1:
            fecha_inicio_servicios_ajuste = st.date_input("Fecha vigencia", inst["fecha_inicio_servicios_ajuste"], disabled=solo_lectura)
        
        with col2:
            scdsv_ps3 = st.checkbox("SCDSV", inst["scdsv_ps3"], disabled=solo_lectura)
            fijo = st.checkbox("Fijo", inst["fijo"], disabled=solo_lectura)
            sin_servicio_ajuste = st.checkbox("Sin servicios ajuste", inst["sin_servicio_ajuste"], disabled=solo_lectura)
    
        # ---------------------------------------------------------------------
        # CODIGOS ASOCIADOS
        # ---------------------------------------------------------------------
        st.subheader("🟦 CÓDIGOS ASOCIADOS")
    
        cod_representante = st.text_input("Cod representante", inst["cod_representante"], disabled=solo_lectura)
        cod_distribuidora = st.text_input("Cod distribuidora", inst["cod_distribuidora"], disabled=solo_lectura)
    
        # ---------------------------------------------------------------------
        # INSTALACIONES NO FOTOVOLTAICAS
        # ---------------------------------------------------------------------
        st.subheader("🟦 INSTALACIONES NO FOTOVOLTAICAS")
    
        fecha_inicio_reg_retributivo = st.date_input("Fecha inicio reg retributivo", inst["fecha_inicio_reg_retributivo"], disabled=solo_lectura)
        
        # ---------------------------------------------------------------------
        # TIPO DE INSTALACION/PREFO
        # ---------------------------------------------------------------------
        st.subheader("🟦 TIPO INSTALACIÓN / PREFO")
        
        col1, col2 = st.columns(2)
        with col1:
            cod_tipo_instalacion = st.text_input("Cod tipo instalación", inst["cod_tipo_instalacion"], disabled=solo_lectura)
            fecha_aplicacion_prefo = st.date_input("Fecha inicio PREFO", inst["fecha_aplicacion_prefo"], disabled=solo_lectura)
            num_exp_reg = st.text_input("Nº exp pre registro", inst["num_exp_reg"], disabled=solo_lectura)
        
        with col2:
            cod_autonomico = st.text_input("Cod autonómico", inst["cod_autonomico"], disabled=solo_lectura)
            cod_ministerio = st.text_input("Cod ministerio", inst["cod_ministerio"], disabled=solo_lectura)
    
    with col_cuerpo3:
        # ---------------------------------------------------------------------
        # FACTURACION
        # ---------------------------------------------------------------------
        st.subheader("🟦 FACTURACIÓN")
    
        regimen_retributivo_especifico = st.checkbox("Régimen retributivo específico", inst["regimen_retributivo_especifico"], disabled=solo_lectura)
        codigo_it = st.text_input("Código IT", inst["codigo_it"], disabled=solo_lectura)
    
        # ---------------------------------------------------------------------
        # AUTOCONSUMO
        # ---------------------------------------------------------------------
        st.subheader("🟦 AUTOCONSUMO")
    
        autoconsumo = st.checkbox("Autoconsumo", inst["autoconsumo"], disabled=solo_lectura)
        tipo_autoconsumo = st.text_input("Tipo", inst["tipo_autoconsumo"], disabled=solo_lectura)
        num_registro = st.text_input("Nº registro", inst["num_registro"], disabled=solo_lectura)
    
        # ---------------------------------------------------------------------
        # TECNOLOGIA DE SEGUIMIENTO
        # ---------------------------------------------------------------------
        st.subheader("🟦 TECNOLOGÍA DE SEGUIMIENTO")
    
        col1, col2, col3 = st.columns(3)
        with col1:
            subtecnologia_1 = st.text_input("Subtecnología 1", inst["subtecnologia_1"], disabled=solo_lectura)
            porcentaje_s1 = st.number_input("% S1", value=float(inst["porcentaje_s1"] or 0), disabled=solo_lectura)
        
        with col2:
            subtecnologia_2 = st.text_input("Subtecnología 2", inst["subtecnologia_2"], disabled=solo_lectura)
            porcentaje_s2 = st.number_input("% S2", value=float(inst["porcentaje_s2"] or 0), disabled=solo_lectura)
        
        with col3:
            subtecnologia_3 = st.text_input("Subtecnología 3", inst["subtecnologia_3"], disabled=solo_lectura)
            porcentaje_s3 = st.number_input("% S3", value=float(inst["porcentaje_s3"] or 0), disabled=solo_lectura)
    
        # ---------------------------------------------------------------------
        # DOCUMENTACION APORTADA
        # --------------------------------------------------------------------- 
        st.subheader("🟦 DOCUMENTACIÓN APORTADA")
        
        col1, col2 = st.columns(2)
        with col1:
            apm = st.checkbox("APM compulsada", inst["apm"], disabled=solo_lectura)
            raipre = st.checkbox("RAIPRE", inst["raipre"], disabled=solo_lectura)
            prefo = st.checkbox("PREFO", inst["prefo"], disabled=solo_lectura)
            cert_cil = st.checkbox("Cert CIL", inst["cert_cil"], disabled=solo_lectura)
            acuerdo = st.checkbox("Acuerdo", inst["acuerdo"], disabled=solo_lectura)
            
        with col2:
            datos_contacto = st.checkbox("Datos contacto", inst["datos_contacto"], disabled=solo_lectura)
            contrato = st.checkbox("Contrato", inst["contrato"], disabled=solo_lectura)
            doc_ccc = st.checkbox("Doc CCC", inst["doc_ccc"], disabled=solo_lectura)
            centro_control = st.checkbox("Centro de control", inst["centro_control"], disabled=solo_lectura)   
    
    with col_cuerpo4:
        
        # ---------------------------------------------------------------------
        # ALTA BBD
        # ---------------------------------------------------------------------
        st.subheader("🟦 ALTA BBDD")
        fecha_alta_registro = st.date_input("Fecha alta BBDD", inst["fecha_alta_registro"], disabled=solo_lectura)
        # ---------------------------------------------------------------------
        # ESTADO LEGAL
        # ---------------------------------------------------------------------
        st.subheader("🟦 ESTADO LEGAL")
        
        fecha_inicio_representacion = st.date_input("Fecha inicio representación", inst["fecha_inicio_representacion"], disabled=solo_lectura)
        subrogacion = st.checkbox("Subrogación", inst["subrogacion"], disabled=solo_lectura)
        cambio_titularidad = st.checkbox("Cambio titularidad", inst["cambio_titularidad"], disabled=solo_lectura)
        fecha_fin_representacion = st.date_input("Fecha fin representación", inst["fecha_fin_representacion"], disabled=solo_lectura)
        vigente = st.checkbox("Vigente", inst["vigente"], disabled=solo_lectura)
        activa_en_sicilia = st.checkbox("Activa en Sicilia", inst["activa_en_sicilia"], disabled=solo_lectura)