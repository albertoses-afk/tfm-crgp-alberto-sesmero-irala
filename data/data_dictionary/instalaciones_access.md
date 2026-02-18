### Diccionario de datos – Instalaciones (instalaciones\_access)

**1. Descripción general**



Este documento describe la estructura y el significado funcional de los campos que componen la fuente de datos de instalaciones energéticas, procedente de un sistema legacy (Access) y utilizada como base para la construcción del modelo histórico de instalaciones en el proyecto.



Cada registro representa una instalación generadora de energía eléctrica, incluyendo información administrativa, técnica, contractual y de estado legal, así como sus relaciones con el sistema eléctrico (puntos de medida, servicios de ajuste, autoconsumo, etc.).



Esta fuente constituye la entrada principal del dominio de instalaciones dentro del pipeline de datos y alimenta el modelo histórico implementado mediante Slowly Changing Dimensions (SCD Tipo 2).



**2. Identificadores principales**



**Campo			Tipo		Descripción**

cod\_central		STRING		Código interno de la central o instalación generadora.

cod\_cil			STRING		Código CIL (Código de Identificación de la Instalación). Identificador único de la instalación en el sistema eléctrico.

nombre\_central		STRING		Nombre descriptivo de la central o instalación.

cod\_pr\_central		STRING		Código provincial asociado a la central.



**3. Localización y características generales**



**Campo			Tipo		Descripción**

municipio		STRING		Municipio donde se ubica físicamente la instalación.

estacion\_asociada	STRING		Estación o subestación eléctrica asociada a la instalación.

cod\_ine			STRING		Código INE del municipio.

zona\_climatica		STRING		Zona climática asociada a la instalación, utilizada para análisis energéticos y regulatorios.



**4. Titularidad y representación**



**Campo				Tipo		Descripción**

titular				STRING		Nombre del titular de la instalación.

cif				STRING		CIF/NIF del titular de la instalación.

cod\_tit\_inst			STRING		Código interno del titular de la instalación.

codigo\_sap			STRING		Código SAP asociado al titular o contrato.

numero\_contrato			STRING		Número de contrato asociado a la instalación.

fecha\_inicio\_titular		DATE		Fecha de inicio de la titularidad.

fecha\_fin\_titular		DATE		Fecha de fin de la titularidad.

fecha\_inicio\_representacion	DATE		Fecha de inicio de la representación de la instalación.

fecha\_fin\_representacion	DATE		Fecha de fin de la representación.



**5. Fechas relevantes de la instalación**



**Campo			Tipo		Descripción**

fecha\_acta\_pmarcha	DATE		Fecha del acta de puesta en marcha de la instalación.

fecha\_alta\_registro	DATE		Fecha de alta de la instalación en el sistema de registro.



**6. Unidades de programación (UP)**



Las unidades de programación representan agrupaciones operativas utilizadas para la gestión de la generación.



**Campo			Tipo		Descripción**

up1			STRING		Código de la Unidad de Programación 1.

fecha\_inicio\_up1	DATE		Fecha de inicio de la UP1.

fecha\_fin\_up1		DATE		Fecha de fin de la UP1.

up2			STRING		Código de la Unidad de Programación 2.

fecha\_inicio\_up2	DATE		Fecha de inicio de la UP2.

fecha\_fin\_up2		DATE		Fecha de fin de la UP2.

up3			STRING		Código de la Unidad de Programación 3.

fecha\_inicio\_up3	DATE		Fecha de inicio de la UP3.

fecha\_fin\_up3		DATE		Fecha de fin de la UP3.



**7. Datos técnicos de la instalación**



**Campo			Tipo		Descripción**

potencia\_fase		DOUBLE		Potencia nominal por fase (kW).

potencia\_pico		DOUBLE		Potencia pico instalada (kWp).

potencia\_inversor	DOUBLE		Potencia del inversor asociado (kW).

pf			STRING		Punto frontera de la instalación dentro del sistema eléctrico.

fecha\_inicio\_pf		DATE		Fecha de inicio de vigencia del punto frontera.

coef\_perdidas		DOUBLE		Coeficiente de pérdidas eléctricas aplicable.

tipo\_punto		STRING		Tipo de punto de conexión o medida.



**8. Servicios de ajuste y régimen retributivo**



**Campo				Tipo		Descripción**

fecha\_inicio\_servicios\_ajuste	DATE		Fecha de inicio de participación en servicios de ajuste.

scdsv\_ps3			BOOLEAN		Indicador de participación en SCDSV / PS3.

fijo				BOOLEAN		Indicador de servicio fijo.

sin\_servicio\_ajuste		BOOLEAN		Indica que la instalación no presta servicios de ajuste.

regimen\_retributivo\_especifico	BOOLEAN		Indica si aplica un régimen retributivo específico.

codigo\_it			STRING		Código IT asociado a la instalación.

fecha\_aplicacion\_prefo		DATE		Fecha de aplicación del PREFO.

fecha\_inicio\_reg\_retributivo	DATE		Inicio del régimen retributivo.



**9. Tecnología y subtecnologías**



**Campo			Tipo		Descripción**

subtecnologia\_1		STRING		Subtecnología principal.

porcentaje\_s1		DOUBLE		Porcentaje asociado a la subtecnología 1.

subtecnologia\_2		STRING		Subtecnología secundaria.

porcentaje\_s2		DOUBLE		Porcentaje asociado a la subtecnología 2.

subtecnologia\_3		STRING		Subtecnología terciaria.

porcentaje\_s3		DOUBLE		Porcentaje asociado a la subtecnología 3.



**10. Telemedida y comunicaciones**



**Campo			Tipo		Descripción**

ip\_num\_telefono		STRING		Número de teléfono o IP del sistema de telemedida.

direccion\_enlace	STRING		Dirección de enlace de comunicaciones.

direccion\_pm		STRING		Dirección del punto de medida.

clave			STRING		Clave asociada al sistema de medida o comunicaciones.



**11. Estado legal y documentación**



**Campo			Tipo		Descripción**

contrato		BOOLEAN		Indica si existe contrato activo.

acuerdo			BOOLEAN		Indica si existe acuerdo formalizado.

vigente			BOOLEAN		Indica si la instalación está vigente.

cambio\_titularidad	BOOLEAN		Indica si ha existido cambio de titularidad.

subrogacion		BOOLEAN		Indica si ha existido subrogación.

fecha\_subrogacion	DATE		Fecha de la subrogación.

datos\_contacto		BOOLEAN		Indica si se dispone de datos de contacto.

doc\_ccc			BOOLEAN		Indica si existe documentación CCC.

centro\_control		BOOLEAN		Indica si existe centro de control asociado.



**12. Autoconsumo y agrupaciones**



**Campo			Tipo		Descripción**

autoconsumo		BOOLEAN		Indica si la instalación es de autoconsumo.

tipo\_autoconsumo	STRING		Tipo de autoconsumo.

num\_registro		STRING		Número de registro de autoconsumo.

activa\_en\_sicilia	BOOLEAN		Indica si la instalación está activa en el sistema SICILIA.

cod\_agrup		STRING		Código de agrupación.

pot\_agrup		DOUBLE		Potencia asociada a la agrupación.

f\_alta\_agrup		DATE		Fecha de alta en la agrupación.

f\_baja\_agrup		DATE		Fecha de baja de la agrupación.



**13. Peajes y comercialización**



**Campo			Tipo		Descripción**

num\_exp\_reg		STRING		Número de expediente de registro.

poliza\_suministro	STRING		Póliza de suministro asociada.

poliza\_peaje\_generacion	STRING		Póliza de peaje de generación.

peaje\_historico		BOOLEAN		Indica si aplica peaje histórico.

peaje			BOOLEAN		Indica si aplica peaje.

peaje\_edl		BOOLEAN		Indica si aplica peaje EDL.

propiedad\_contador	STRING		Propietario del contador.

autorizacion\_peajes	BOOLEAN		Indica si existe autorización de peajes.



**14. Observaciones**



**Campo			Tipo		Descripción**

observaciones		STRING		Campo de texto libre para observaciones asociadas a la instalación.



**15. Campos adicionales**



**Campo			Tipo		Descripción**

fecha\_alta\_registro	DATE		Fecha de alta administrativa de la instalación en el sistema. Representa el inicio de vigencia funcional inicial de la instalación dentro del modelo.

potencia\_inversor	DOUBLE		Potencia nominal del inversor asociado a la instalación (kW).

pm1			STRING		Identificador del primer punto de medida asociado a la instalación.

pm2			STRING		Identificador del segundo punto de medida asociado a la instalación, en caso de existir.









