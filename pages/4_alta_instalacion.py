# -*- coding: utf-8 -*-
import streamlit as st
from datetime import datetime

# Servicio de acceso a datos (Athena)
from services.athena_service import run_query

# -----------------------------------------------------------------------------
# Apariencia
# -----------------------------------------------------------------------------

with open("assets/style.css", encoding="utf-8") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.image("assets/logo_Naturgy_ppl.png", width=200)

# -----------------------------------------------------------------------------
# Usuario autenticado
# -----------------------------------------------------------------------------
if "usuario" not in st.session_state:
    st.switch_page("pages/0_login.py")

usuario = st.session_state.usuario["username"]

# -----------------------------------------------------------------------------
# Título y navegación
# -----------------------------------------------------------------------------
if st.button("🏠 Inicio"):
    st.switch_page("app.py")

st.title("➕ Alta de nueva instalación")

# -----------------------------------------------------------------------------
# Formulario
# -----------------------------------------------------------------------------

# Se utiliza st.form para evitar ejecuciones parciales
with st.form("alta_instalacion"):

    col_central, col_titular = st.columns(2)

    with col_central:
        # ---------------------------------------------------------------------
        # CENTRAL
        # ---------------------------------------------------------------------
        st.subheader("🟦 CENTRAL")
        col1, col2 = st.columns(2)
        with col1:
            nombre_central = st.text_input("Central")
            cod_cil = st.text_input("CIL")
            municipio = st.text_input("Municipio")
            cod_central = st.text_input("Cod Central")
        with col2:
            fecha_acta_pmarcha = st.date_input("Fecha APM", value=None)
            cod_pr_central = st.text_input("Cod Prov")
            numero_contrato = st.text_input("Número contrato")

    with col_titular:
        # ---------------------------------------------------------------------
        # TITULAR
        # ---------------------------------------------------------------------
        st.subheader("👤 Titular instalación")
        col1, col2 = st.columns(2)
        with col1:
            titular = st.text_input("Titular")
            codigo_sap = st.text_input("Código SAP")
            fecha_inicio_titular = st.date_input("Fecha inicio titular", value=None)
        with col2:
            cif = st.text_input("CIF")
            cod_tit_inst = st.text_input("Cod Tit Inst")
            fecha_fin_titular = st.date_input("Fecha fin titular", value=None)

    col_cuerpo1, col_cuerpo2, col_cuerpo3, col_cuerpo4 = st.columns(4)
    with col_cuerpo1:
        # ---------------------------------------------------------------------
        # UNIDADES PROGRAMACIÓN
        # ---------------------------------------------------------------------
        st.subheader("⚡ Unidades de Programación")
    
        col1, col2, col3 = st.columns(3)
        with col1:
            up1 = st.text_input("UP1")
            fecha_inicio_up1 = st.date_input("Fecha inicio UP1")
            fecha_fin_up1 = st.date_input("Fecha fin UP1")
        with col2:
            up2 = st.text_input("UP2")
            fecha_inicio_up2 = st.date_input("Fecha inicio UP2")
            fecha_fin_up2 = st.date_input("Fecha fin UP2")
        with col3:
            up3 = st.text_input("UP3")
            fecha_inicio_up3 = st.date_input("Fecha inicio UP3")
            fecha_fin_up3 = st.date_input("Fecha fin UP3")
    
        # ---------------------------------------------------------------------
        # DATOS TÉCNICOS
        # ---------------------------------------------------------------------
        st.subheader("🔋 Datos técnicos")
    
        col1, col2 = st.columns(2)
        with col1:
            pf = st.text_input("PF")
            fecha_inicio_pf = st.date_input("Fecha inicio PF")
            pm1 = st.text_input("PM1")
            potencia_fase = st.number_input("Potencia Fase", value=None)
            potencia_pico = st.number_input("Potencia Pico", value=None)
        
        with col2:
            pm2 = st.text_input("PM2")
            potencia_inversor = st.number_input("Potencia Inversor", value=None)
            tipo_punto = st.text_input("Tipo de Punto")
            coef_perdidas = st.number_input("Coef pérdidas", value=None)
    
        # ---------------------------------------------------------------------
        # DATOS TELEMEDIDA
        # ---------------------------------------------------------------------
    
        st.subheader("🟦 DATOS TELEMEDIDA")
        
        col1, col2 = st.columns(2)
        with col1:
            ip_num_telefono = st.text_input("IP nº teléfono")
            direccion_pm = st.text_input("Dirección PM")
        
        with col2:
            direccion_enlace = st.text_input("Dirección enlace")
            clave = st.text_input("Clave")
    
    with col_cuerpo2:
        # ---------------------------------------------------------------------
        # SERVICIOS DE AJUSTE
        # ---------------------------------------------------------------------
        st.subheader("🛠 Servicios de Ajuste")
    
        col1, col2 = st.columns(2)
        with col1:
            fecha_inicio_servicios_ajuste = st.date_input("Fecha vigencia")
        
        with col2:
            scdsv_ps3 = st.checkbox("SCDSV")
            fijo = st.checkbox("Fijo")
            sin_servicio_ajuste = st.checkbox("Sin servicios ajuste")
    
        # ---------------------------------------------------------------------
        # CODIGOS ASOCIADOS
        # ---------------------------------------------------------------------
        st.subheader("🟦 CÓDIGOS ASOCIADOS")
    
        cod_representante = st.text_input("Cod representante")
        cod_distribuidora = st.text_input("Cod distribuidora")
    
        # ---------------------------------------------------------------------
        # INSTALACIONES NO FOTOVOLTAICAS
        # ---------------------------------------------------------------------
        st.subheader("🟦 INSTALACIONES NO FOTOVOLTAICAS")
    
        fecha_inicio_reg_retributivo = st.date_input("Fecha inicio reg retributivo")
        
        # ---------------------------------------------------------------------
        # TIPO DE INSTALACION/PREFO
        # ---------------------------------------------------------------------
        st.subheader("🟦 TIPO INSTALACIÓN / PREFO")
        
        col1, col2 = st.columns(2)
        with col1:
            cod_tipo_instalacion = st.text_input("Cod tipo instalación")
            fecha_aplicacion_prefo = st.date_input("Fecha inicio PREFO")
            num_exp_reg = st.text_input("Nº exp pre registro")
        
        with col2:
            cod_autonomico = st.text_input("Cod autonómico")
            cod_ministerio = st.text_input("Cod ministerio")
    
    with col_cuerpo3:
        # ---------------------------------------------------------------------
        # FACTURACION
        # ---------------------------------------------------------------------
        st.subheader("🟦 FACTURACIÓN")
    
        regimen_retributivo_especifico = st.checkbox("Régimen retributivo específico")
        codigo_it = st.text_input("Código IT")
    
        # ---------------------------------------------------------------------
        # AUTOCONSUMO
        # ---------------------------------------------------------------------
        st.subheader("🟦 AUTOCONSUMO")
    
        autoconsumo = st.checkbox("Autoconsumo")
        tipo_autoconsumo = st.text_input("Tipo")
        num_registro = st.text_input("Nº registro")
    
        # ---------------------------------------------------------------------
        # TECNOLOGIA DE SEGUIMIENTO
        # ---------------------------------------------------------------------
        st.subheader("🟦 TECNOLOGÍA DE SEGUIMIENTO")
    
        col1, col2, col3 = st.columns(3)
        with col1:
            subtecnologia_1 = st.text_input("Subtecnología 1")
            porcentaje_s1 = st.number_input("% S1", value=None)
        
        with col2:
            subtecnologia_2 = st.text_input("Subtecnología 2")
            porcentaje_s2 = st.number_input("% S2", value=None)
        
        with col3:
            subtecnologia_3 = st.text_input("Subtecnología 3")
            porcentaje_s3 = st.number_input("% S3", value=None)
    
        # ---------------------------------------------------------------------
        # DOCUMENTACION APORTADA
        # ---------------------------------------------------------------------  
        st.subheader("🟦 DOCUMENTACIÓN APORTADA")
        
        col1, col2 = st.columns(2)
        with col1:
            apm = st.checkbox("APM compulsada")
            raipre = st.checkbox("RAIPRE")
            prefo = st.checkbox("PREFO")
            cert_cil = st.checkbox("Cert CIL")
            acuerdo = st.checkbox("Acuerdo")
            
        with col2:
            datos_contacto = st.checkbox("Datos contacto")
            contrato = st.checkbox("Contrato")
            doc_ccc = st.checkbox("Doc CCC")
            centro_control = st.checkbox("Centro de control")   
    
    with col_cuerpo4:
        
        # ---------------------------------------------------------------------
        # ALTA BBD
        # ---------------------------------------------------------------------
        st.subheader("🟦 ALTA BBDD")
        fecha_alta_registro = st.date_input("Fecha alta BBDD")
        # ---------------------------------------------------------------------
        # ESTADO LEGAL
        # ---------------------------------------------------------------------
        st.subheader("🟦 ESTADO LEGAL")
        
        fecha_inicio_representacion = st.date_input("Fecha inicio representación")
        subrogacion = st.checkbox("Subrogación")
        cambio_titularidad = st.checkbox("Cambio titularidad")
        fecha_fin_representacion = st.date_input("Fecha fin representación")
        vigente = st.checkbox("Vigente")
        activa_en_sicilia = st.checkbox("Activa en Sicilia")

    st.markdown("---")
    st.subheader("📝 Añadir observación")
    observacion_inicial = st.text_area("Observación inicial (opcional)")
    
    submit = st.form_submit_button("Crear instalación")


# =====================================================
# Insert inicial SCD Type 2
# =====================================================
if submit:
    
    ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # -------------------------------------------------------------------------
    # Helpers tipados para Athena: nos garantiza que NULL se convierte 
    # correctamente para Athena
    # -------------------------------------------------------------------------
    def sql_str(v): return "CAST(NULL AS VARCHAR)" if v in (None, "") else f"'{v}'"
    def sql_date(v): return "CAST(NULL AS DATE)" if not v else f"DATE '{v}'"
    def sql_num(v): return "CAST(NULL AS DOUBLE)" if v in (None, "") else str(float(v))
    def sql_bool(v): return "true" if v else "false"
    def sql_ts(v): return f"CAST(TIMESTAMP '{v}' AS TIMESTAMP(6))"
    # -------------------------------------------------
    # Inserción SCD2
    # -------------------------------------------------
    # Se crea directamente la primera versión de la instalación:
    # - estado_instalacion = 'ACTIVA'
    # - es_actual = true
    # - vigencia_desde = fecha_inicio_titular
    # - vigencia_hasta = NULL
    query = f"""
    INSERT INTO crgp_db.instalaciones_scd
    SELECT
        {sql_str(cod_central)},
        {sql_str(cod_cil)},
        {sql_str(nombre_central)},
        {sql_str(cod_tit_inst)},
        {sql_str(numero_contrato)},
        {sql_str(titular)},
        {sql_str(cif)},
        {sql_str(codigo_sap)},
        {sql_str(cod_pr_central)},
    
        {sql_str(municipio)},
        CAST(NULL AS VARCHAR),
        CAST(NULL AS VARCHAR),
        CAST(NULL AS VARCHAR),
    
        {sql_date(fecha_inicio_titular)},
        {sql_date(fecha_fin_titular)},
        {sql_date(fecha_inicio_representacion)},
        {sql_date(fecha_fin_representacion)},
        {sql_date(fecha_acta_pmarcha)},
    
        {sql_str(up1)},
        {sql_date(fecha_inicio_up1)},
        {sql_date(fecha_fin_up1)},
        {sql_str(up2)},
        {sql_date(fecha_inicio_up2)},
        {sql_date(fecha_fin_up2)},
        {sql_str(up3)},
        {sql_date(fecha_inicio_up3)},
        {sql_date(fecha_fin_up3)},
    
        {sql_str(cod_tipo_instalacion)},
        {sql_date(fecha_inicio_servicios_ajuste)},
        {sql_bool(scdsv_ps3)},
        {sql_bool(fijo)},
        {sql_bool(sin_servicio_ajuste)},
    
        {sql_bool(regimen_retributivo_especifico)},
        {sql_str(codigo_it)},
        {sql_date(fecha_aplicacion_prefo)},
        {sql_date(fecha_inicio_reg_retributivo)},
    
        {sql_str(cod_representante)},
        {sql_str(cod_distribuidora)},
        {sql_str(tipo_punto)},
    
        {sql_num(potencia_fase)},
        {sql_num(potencia_pico)},
        {sql_str(pf)},
        {sql_date(fecha_inicio_pf)},
        {sql_num(coef_perdidas)},
    
        {sql_str(subtecnologia_1)},
        {sql_num(porcentaje_s1)},
        {sql_str(subtecnologia_2)},
        {sql_num(porcentaje_s2)},
        {sql_str(subtecnologia_3)},
        {sql_num(porcentaje_s3)},
    
        {sql_str(ip_num_telefono)},
        {sql_str(direccion_enlace)},
        {sql_str(direccion_pm)},
        {sql_str(clave)},
    
        {sql_bool(contrato)},
        {sql_bool(acuerdo)},
        {sql_bool(vigente)},
        {sql_bool(cambio_titularidad)},
        {sql_bool(subrogacion)},
        CAST(NULL AS DATE),
    
        {sql_str(cod_ministerio)},
        {sql_str(cod_autonomico)},
        {sql_bool(raipre)},
        {sql_bool(prefo)},
        CAST(NULL AS BOOLEAN),
        {sql_bool(cert_cil)},
        {sql_bool(apm)},
        CAST(NULL AS BOOLEAN),
    
        {sql_bool(datos_contacto)},
        {sql_bool(doc_ccc)},
        {sql_bool(centro_control)},
    
        CAST(NULL AS VARCHAR),
        CAST(NULL AS DOUBLE),
    
        {sql_bool(autoconsumo)},
        {sql_str(tipo_autoconsumo)},
        {sql_str(num_registro)},
        {sql_bool(activa_en_sicilia)},
    
        CAST(NULL AS VARCHAR),
        CAST(NULL AS DOUBLE),
        CAST(NULL AS DATE),
        CAST(NULL AS DATE),
    
        {sql_str(num_exp_reg)},
        CAST(NULL AS VARCHAR),
        CAST(NULL AS BOOLEAN),
        CAST(NULL AS BOOLEAN),
        CAST(NULL AS BOOLEAN),
        CAST(NULL AS VARCHAR),
        CAST(NULL AS BOOLEAN),
        CAST(NULL AS VARCHAR),
    
        {sql_date(fecha_alta_registro)},
        {sql_num(potencia_inversor)},
        {sql_str(pm1)},
        {sql_str(pm2)},
    
        'ACTIVA',
        CAST({sql_date(fecha_inicio_titular)} AS TIMESTAMP(6)),
        CAST(NULL AS TIMESTAMP(6)),
        true,
    
        {sql_str(usuario)},
        CAST(current_timestamp AS TIMESTAMP(6)),
        {sql_str(usuario)},
        CAST(current_timestamp AS TIMESTAMP(6))
    """

    run_query(query)
    
    if observacion_inicial.strip() != "":
        run_query(f"""
            INSERT INTO crgp_db.instalaciones_observaciones
            VALUES (
                '{cod_cil}',
                current_timestamp,
                '{usuario}',
                '{observacion_inicial.replace("'", "''")}'
            )
        """)

    
    st.success("Instalación creada con histórico correctamente.")
    st.switch_page("pages/1_busqueda.py")



