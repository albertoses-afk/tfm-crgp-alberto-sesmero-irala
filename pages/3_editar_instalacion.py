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

if st.button("🔙 Volver a búsqueda"):
    st.switch_page("pages/1_busqueda.py")

st.title("✏️ Editar instalación")

# -----------------------------------------------------------------------------
# Recuperar instalación seleccionada
# -----------------------------------------------------------------------------
cod_cil = st.session_state.get("selected_cil")

if not cod_cil:
    st.warning("No hay ninguna instalación seleccionada.")
    st.stop()

# -----------------------------------------------------------------------------
# Cargar última información de la instalación (SCD TYPE 2)
# -----------------------------------------------------------------------------

# Se obtiene únicamente la versión más reciente
query_actual = f"""
SELECT *
FROM crgp_db.instalaciones_scd
WHERE cod_cil = '{cod_cil}'
ORDER BY fecha_modificacion DESC
LIMIT 1
"""

df_actual = run_query(query_actual)

if df_actual.empty:
    st.error("No se ha encontrado la instalación.")
    st.stop()

inst = df_actual.iloc[0]

# -----------------------------------------------------------------------------
# Información actual y navegación a ficha e histórico
# -----------------------------------------------------------------------------
st.subheader("📌 Información actual registrada")

estado = st.session_state.df_resultados.iloc[0]["estado_instalacion"]
if estado == "ACTIVA":
    st.success("🟢 Instalación ACTIVA")
else:
    st.warning("⚪ Instalación HISTÓRICA")
    
st.write(f"**Vigencia desde:** {inst['vigencia_desde']}")
st.write(f"**Vigencia hasta:** {inst['vigencia_hasta']}")

st.markdown("---")

# Botones de navegación contextual
col1, col2 = st.columns(2)

with col1:
    if st.button("📄 Ver ficha de instalación"):
        st.switch_page("pages/2_ficha_instalacion.py")

with col2:
    if st.button("Histórico instalación"):
        st.switch_page("pages/7_historico_instalacion.py")

# -----------------------------------------------------------------------------
# Formulario de edición
# -----------------------------------------------------------------------------

# Se utiliza st.form para evitar ejecuciones parciales
with st.form("editar_instalacion"):
    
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
            municipio = st.text_input("Municipio", inst["municipio"])
            cod_central = st.text_input("Cod Central", inst["cod_central"])       
        
        with col2:
            fecha_acta_pmarcha = st.date_input("Fecha APM", inst["fecha_acta_pmarcha"])
            cod_pr_central = st.text_input("Cod Prov", inst["cod_pr_central"])
            numero_contrato = st.text_input("Número contrato", inst["numero_contrato"])
            
            
    
    with col_titular:
        # ---------------------------------------------------------------------
        # TITULAR
        # ---------------------------------------------------------------------
        st.subheader("👤 Titular instalación")
    
        col1, col2 = st.columns(2)
        with col1:
            titular = st.text_input("Titular", inst["titular"])
            codigo_sap = st.text_input("Código SAP", inst["codigo_sap"])
            fecha_inicio_titular = st.date_input("Fecha inicio titular", inst["fecha_inicio_titular"])
        
        with col2:
            cif = st.text_input("CIF", inst["cif"])
            cod_tit_inst = st.text_input("Cod Tit Inst", inst["cod_tit_inst"])
            fecha_fin_titular = st.date_input("Fecha fin titular", inst["fecha_fin_titular"])

    with col_vigencia:
        # ---------------------------------------------------------------------
        # VIGENCIA
        # ---------------------------------------------------------------------
        st.subheader("✔️ Estado Instalación")
        
        estado_activo = st.checkbox("Instalación activa", inst["es_actual"])
        
        nueva_vigencia_desde = None
        if estado_activo and inst["estado_instalacion"] != "ACTIVA":
            nueva_vigencia_desde = st.date_input(
                "Nueva fecha vigencia desde",
                datetime.today()
            )

    col_cuerpo1, col_cuerpo2, col_cuerpo3, col_cuerpo4 = st.columns(4)
    with col_cuerpo1:
        # ---------------------------------------------------------------------
        # UNIDADES PROGRAMACIÓN
        # ---------------------------------------------------------------------
        st.subheader("⚡ Unidades de Programación")
    
        col1, col2, col3 = st.columns(3)
        with col1:
            up1 = st.text_input("UP1", inst["up1"])
            fecha_inicio_up1 = st.date_input("Fecha inicio UP1", inst["fecha_inicio_up1"])
            fecha_fin_up1 = st.date_input("Fecha fin UP1", inst["fecha_fin_up1"])
        with col2:
            up2 = st.text_input("UP2", inst["up2"])
            fecha_inicio_up2 = st.date_input("Fecha inicio UP2", inst["fecha_inicio_up2"])
            fecha_fin_up2 = st.date_input("Fecha fin UP2", inst["fecha_fin_up2"])
        with col3:
            up3 = st.text_input("UP3", inst["up3"])
            fecha_inicio_up3 = st.date_input("Fecha inicio UP3", inst["fecha_inicio_up3"])
            fecha_fin_up3 = st.date_input("Fecha fin UP3", inst["fecha_fin_up3"])
    
        # ---------------------------------------------------------------------
        # DATOS TÉCNICOS
        # ---------------------------------------------------------------------
        st.subheader("🔋 Datos técnicos")
    
        col1, col2 = st.columns(2)
        with col1:
            pf = st.text_input("PF", inst["pf"])
            fecha_inicio_pf = st.date_input("Fecha inicio PF", inst["fecha_inicio_pf"])
            pm1 = st.text_input("PM1", inst["pm1"])
            potencia_fase = st.number_input("Potencia Fase", value=float(inst["potencia_fase"] or 0))
            potencia_pico = st.number_input("Potencia Pico", value=float(inst["potencia_pico"] or 0))
        
        with col2:
            pm2 = st.text_input("PM2", inst["pm2"])
            potencia_inversor = st.number_input("Potencia Inversor", value=float(inst["potencia_inversor"] or 0))
            tipo_punto = st.text_input("Tipo de Punto", inst["tipo_punto"])
            coef_perdidas = st.number_input("Coef pérdidas", value=float(inst["coef_perdidas"] or 0))
    
        # ---------------------------------------------------------------------
        # DATOS TELEMEDIDA
        # ---------------------------------------------------------------------
    
        st.subheader("🟦 DATOS TELEMEDIDA")
        
        col1, col2 = st.columns(2)
        with col1:
            ip_num_telefono = st.text_input("IP nº teléfono", inst["ip_num_telefono"])
            direccion_pm = st.text_input("Dirección PM", inst["direccion_pm"])
        
        with col2:
            direccion_enlace = st.text_input("Dirección enlace", inst["direccion_enlace"])
            clave = st.text_input("Clave", inst["clave"])
    
    with col_cuerpo2:
        # ---------------------------------------------------------------------
        # SERVICIOS DE AJUSTE
        # ---------------------------------------------------------------------
        st.subheader("🛠 Servicios de Ajuste")
    
        col1, col2 = st.columns(2)
        with col1:
            fecha_inicio_servicios_ajuste = st.date_input("Fecha vigencia", inst["fecha_inicio_servicios_ajuste"])
        
        with col2:
            scdsv_ps3 = st.checkbox("SCDSV", inst["scdsv_ps3"])
            fijo = st.checkbox("Fijo", inst["fijo"])
            sin_servicio_ajuste = st.checkbox("Sin servicios ajuste", inst["sin_servicio_ajuste"])
    
        # ---------------------------------------------------------------------
        # CODIGOS ASOCIADOS
        # ---------------------------------------------------------------------
        st.subheader("🟦 CÓDIGOS ASOCIADOS")
    
        cod_representante = st.text_input("Cod representante", inst["cod_representante"])
        cod_distribuidora = st.text_input("Cod distribuidora", inst["cod_distribuidora"])
    
        # ---------------------------------------------------------------------
        # INSTALACIONES NO FOTOVOLTAICAS
        # ---------------------------------------------------------------------
        st.subheader("🟦 INSTALACIONES NO FOTOVOLTAICAS")
    
        fecha_inicio_reg_retributivo = st.date_input("Fecha inicio reg retributivo", inst["fecha_inicio_reg_retributivo"])
        
        # ---------------------------------------------------------------------
        # TIPO DE INSTALACION/PREFO
        # ---------------------------------------------------------------------
        st.subheader("🟦 TIPO INSTALACIÓN / PREFO")
        
        col1, col2 = st.columns(2)
        with col1:
            cod_tipo_instalacion = st.text_input("Cod tipo instalación", inst["cod_tipo_instalacion"])
            fecha_aplicacion_prefo = st.date_input("Fecha inicio PREFO", inst["fecha_aplicacion_prefo"])
            num_exp_reg = st.text_input("Nº exp pre registro", inst["num_exp_reg"])
        
        with col2:
            cod_autonomico = st.text_input("Cod autonómico", inst["cod_autonomico"])
            cod_ministerio = st.text_input("Cod ministerio", inst["cod_ministerio"])
    
    with col_cuerpo3:
        # ---------------------------------------------------------------------
        # FACTURACION
        # ---------------------------------------------------------------------
        st.subheader("🟦 FACTURACIÓN")
    
        regimen_retributivo_especifico = st.checkbox("Régimen retributivo específico", inst["regimen_retributivo_especifico"])
        codigo_it = st.text_input("Código IT", inst["codigo_it"])
    
        # ---------------------------------------------------------------------
        # AUTOCONSUMO
        # ---------------------------------------------------------------------
        st.subheader("🟦 AUTOCONSUMO")
    
        autoconsumo = st.checkbox("Autoconsumo", inst["autoconsumo"])
        tipo_autoconsumo = st.text_input("Tipo", inst["tipo_autoconsumo"])
        num_registro = st.text_input("Nº registro", inst["num_registro"])
    
        # ---------------------------------------------------------------------
        # TECNOLOGIA DE SEGUIMIENTO
        # ---------------------------------------------------------------------
        st.subheader("🟦 TECNOLOGÍA DE SEGUIMIENTO")
    
        col1, col2, col3 = st.columns(3)
        with col1:
            subtecnologia_1 = st.text_input("Subtecnología 1", inst["subtecnologia_1"])
            porcentaje_s1 = st.number_input("% S1", value=float(inst["porcentaje_s1"] or 0))
        
        with col2:
            subtecnologia_2 = st.text_input("Subtecnología 2", inst["subtecnologia_2"])
            porcentaje_s2 = st.number_input("% S2", value=float(inst["porcentaje_s2"] or 0))
        
        with col3:
            subtecnologia_3 = st.text_input("Subtecnología 3", inst["subtecnologia_3"])
            porcentaje_s3 = st.number_input("% S3", value=float(inst["porcentaje_s3"] or 0))
    
        # ---------------------------------------------------------------------
        # DOCUMENTACION APORTADA
        # --------------------------------------------------------------------- 
        st.subheader("🟦 DOCUMENTACIÓN APORTADA")
        
        col1, col2 = st.columns(2)
        with col1:
            apm = st.checkbox("APM compulsada", inst["apm"])
            raipre = st.checkbox("RAIPRE", inst["raipre"])
            prefo = st.checkbox("PREFO", inst["prefo"])
            cert_cil = st.checkbox("Cert CIL", inst["cert_cil"])
            acuerdo = st.checkbox("Acuerdo", inst["acuerdo"])
            
        with col2:
            datos_contacto = st.checkbox("Datos contacto", inst["datos_contacto"])
            contrato = st.checkbox("Contrato", inst["contrato"])
            doc_ccc = st.checkbox("Doc CCC", inst["doc_ccc"])
            centro_control = st.checkbox("Centro de control", inst["centro_control"])   
    
    with col_cuerpo4:
        
        # ---------------------------------------------------------------------
        # ALTA BBD
        # ---------------------------------------------------------------------
        st.subheader("🟦 ALTA BBDD")
        fecha_alta_registro = st.date_input("Fecha alta BBDD", inst["fecha_alta_registro"])
        # ---------------------------------------------------------------------
        # ESTADO LEGAL
        # ---------------------------------------------------------------------
        st.subheader("🟦 ESTADO LEGAL")
        
        fecha_inicio_representacion = st.date_input("Fecha inicio representación", inst["fecha_inicio_representacion"])
        subrogacion = st.checkbox("Subrogación", inst["subrogacion"])
        cambio_titularidad = st.checkbox("Cambio titularidad", inst["cambio_titularidad"])
        fecha_fin_representacion = st.date_input("Fecha fin representación", inst["fecha_fin_representacion"])
        vigente = st.checkbox("Vigente", inst["vigente"])
        activa_en_sicilia = st.checkbox("Activa en Sicilia", inst["activa_en_sicilia"])

    submit = st.form_submit_button("Guardar cambios")


# -----------------------------------------------------------------------------
# Proceso SCD Type 2
# -----------------------------------------------------------------------------
if submit:

    ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # -------------------------------------------------------------------------
    # Helpers tipados para Athena: nos garantiza que NULL se convierte 
    # correctamente para Athena
    # -------------------------------------------------------------------------
    def sql_str(v):
        return "CAST(NULL AS VARCHAR)" if v in (None, "") else f"'{v}'"

    def sql_date(v):
        return "CAST(NULL AS DATE)" if v in (None, "") else f"DATE '{v}'"

    def sql_num(v):
        return "CAST(NULL AS DOUBLE)" if v in (None, "") else str(float(v))

    def sql_bool(v):
        return "true" if v else "false"

    def sql_ts(v):
        return f"CAST(TIMESTAMP '{v}' AS TIMESTAMP(6))"


    # -------------------------------------------------------------------------
    # Calcular estado y vigencias reales de negocio
    # -------------------------------------------------------------------------
    estado_anterior_activo = inst["estado_instalacion"] == "ACTIVA"
    
    if estado_activo and estado_anterior_activo:
        # Sigue activa → no cambia vigencia
        vigencia_desde_sql = "vigencia_desde"
        vigencia_hasta_sql = "CAST(NULL AS TIMESTAMP(6))"
        estado_instalacion_sql = "'ACTIVA'"
        es_actual_sql = "true"
    
    elif not estado_activo and estado_anterior_activo:
        # Se da de baja
        vigencia_desde_sql = "vigencia_desde"
        vigencia_hasta_sql = sql_ts(ahora)
        estado_instalacion_sql = "'BAJA'"
        es_actual_sql = "false"
    
    elif estado_activo and not estado_anterior_activo:
        # Reactivación
        vigencia_desde_sql = sql_date(nueva_vigencia_desde)
        vigencia_hasta_sql = "CAST(NULL AS TIMESTAMP(6))"
        estado_instalacion_sql = "'ACTIVA'"
        es_actual_sql = "true"
    
    else:
        # Sigue de baja sin cambios
        vigencia_desde_sql = "vigencia_desde"
        vigencia_hasta_sql = "vigencia_hasta"
        estado_instalacion_sql = "'BAJA'"
        es_actual_sql = "false"
        
        
    #Cerrar versión anterior
    cerrar_query = f"""
    UPDATE crgp_db.instalaciones_scd
    SET es_actual = false,
        vigencia_hasta = {sql_ts(ahora)}
    WHERE cod_cil = '{cod_cil}'
      AND fecha_modificacion = TIMESTAMP '{inst["fecha_modificacion"]}'
    """
    run_query(cerrar_query)

    #Insertar nueva versión (SCD2)
    insertar_query = f"""
    INSERT INTO crgp_db.instalaciones_scd
    SELECT
        {sql_str(cod_central)},
        cod_cil,
        nombre_central,
        {sql_str(cod_tit_inst)},
        {sql_str(numero_contrato)},
        {sql_str(titular)},
        {sql_str(cif)},
        {sql_str(codigo_sap)},
        {sql_str(cod_pr_central)},
        municipio,
        estacion_asociada,
        cod_ine,
        zona_climatica,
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
        CAST(fecha_inicio_pf AS DATE),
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
        CAST(fecha_subrogacion AS DATE),
        {sql_str(cod_ministerio)},
        {sql_str(cod_autonomico)},
        {sql_bool(raipre)},
        {sql_bool(prefo)},
        CAST(rpm AS BOOLEAN),
        {sql_bool(cert_cil)},
        {sql_bool(apm)},
        CAST(co_venta AS BOOLEAN),
        {sql_bool(datos_contacto)},
        {sql_bool(doc_ccc)},
        {sql_bool(centro_control)},
        CAST(poliza_suministro AS VARCHAR),
        CAST(potencia_poliza_suministro AS DOUBLE),
        {sql_bool(autoconsumo)},
        {sql_str(tipo_autoconsumo)},
        {sql_str(num_registro)},
        {sql_bool(activa_en_sicilia)},
        CAST(cod_agrup AS VARCHAR),
        CAST(pot_agrup AS DOUBLE),
        CAST(f_alta_agrup AS DATE),
        CAST(f_baja_agrup AS DATE),
        {sql_str(num_exp_reg)},
        CAST(poliza_peaje_generacion AS VARCHAR),
        CAST(peaje_historico AS BOOLEAN),
        CAST(peaje AS BOOLEAN),
        CAST(peaje_edl AS BOOLEAN),
        CAST(propiedad_contador AS VARCHAR),
        CAST(autorizacion_peajes AS BOOLEAN),
        CAST(observaciones AS VARCHAR),
        {sql_date(fecha_alta_registro)},
        {sql_num(potencia_inversor)},
        {sql_str(pm1)},
        {sql_str(pm2)},
        {estado_instalacion_sql},
        {vigencia_desde_sql},
        {vigencia_hasta_sql},
        {es_actual_sql},
        {sql_str(usuario)},
        CAST(current_timestamp AS TIMESTAMP(6)),
        {sql_str(usuario)},
        CAST(current_timestamp AS TIMESTAMP(6))

    FROM crgp_db.instalaciones_scd
    WHERE cod_cil = '{cod_cil}'
    ORDER BY fecha_modificacion DESC
    LIMIT 1
    """
    run_query(insertar_query)
    
    st.success("Instalación actualizada correctamente.")
    st.switch_page("pages/2_ficha_instalacion.py")
