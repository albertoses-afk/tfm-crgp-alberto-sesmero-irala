**0. Dominio Instalaciones – Modelo de Datos y ETL**



Esta carpeta contiene los scripts SQL relacionados con el \*\*dominio de instalaciones\*\*, que actúa como \*\*dato maestro\*\* del proyecto CRGP (Centro de Regulación de Generación).



Las instalaciones representan los activos de generación eléctrica gestionados por la comercializadora y constituyen el eje central sobre el que se relacionan el resto de dominios: medidas, anomalías, KPIs y visualización.



**1. Objetivo del dominio**



El objetivo de este conjunto de scripts es:



\- Integrar información de instalaciones procedente de sistemas legacy (Access).

\- Normalizar y persistir los datos en un modelo cloud.

\- Mantener el \*\*histórico completo de cambios\*\* en los atributos de cada instalación.

\- Facilitar su explotación desde aplicaciones analíticas y de visualización.



**2. Modelo de datos**



El dominio de instalaciones se estructura en dos capas principales:



&nbsp;	1. Staging (`stg\_instalaciones\_access`)



&nbsp;	- Tabla externa sobre ficheros CSV en Amazon S3.

&nbsp;	- Refleja la estructura original del fichero de origen.

&nbsp;	- No contiene lógica de negocio ni control de histórico.

&nbsp;	- Sirve como punto de entrada al pipeline.



&nbsp;	2. Curated / SCD (`instalaciones\_scd`)



&nbsp;	- Tabla Iceberg con control de histórico \*\*SCD Type 2\*\*.

&nbsp;	- Cada cambio relevante genera una nueva versión de la instalación.

&nbsp;	- Incluye campos de auditoría y vigencia temporal.



&nbsp;	Campos clave de control:



&nbsp;	- `vigencia\_desde`

&nbsp;	- `vigencia\_hasta`

&nbsp;	- `es\_actual`

&nbsp;	- `fecha\_creacion`

&nbsp;	- `fecha\_modificacion`

&nbsp;	- `estado\_instalacion`



**3. Flujo ETL de instalaciones**



El proceso de carga sigue las siguientes etapas:



&nbsp;	1. \*\*Carga de datos en bruto\*\*

&nbsp;	   - Fichero CSV exportado desde Access.

&nbsp;	   - Almacenado en Amazon S3.



&nbsp;	2. \*\*Creación de tabla staging\*\*

&nbsp;	   - Definición de la tabla externa en Athena.

&nbsp;	   - Lectura directa del fichero sin transformación.



&nbsp;	3. \*\*Migración a SCD\*\*

&nbsp;	   - Conversión de tipos.

&nbsp;	   - Normalización de valores.

&nbsp;	   - Inserción controlada en tabla Iceberg.

&nbsp;	   - Gestión de vigencias y estado de la instalación.



&nbsp;	4. \*\*Explotación\*\*

&nbsp;	   - Consulta de la última versión de cada instalación.

&nbsp;	   - Acceso al histórico completo de cambios.

&nbsp;	   - Integración con Streamlit.



**4. Justificación del uso de SCD Type 2**



El uso de un modelo SCD Type 2 se justifica por:



\- Cambios frecuentes en datos de titularidad.

\- Modificaciones contractuales y técnicas.

\- Altas, bajas y reactivaciones de instalaciones.

\- Necesidad de trazabilidad histórica para análisis y auditoría.



Este enfoque permite responder preguntas como:



\- ¿Qué datos tenía una instalación en una fecha concreta?

\- ¿Cuándo se produjo un cambio de titular?

\- ¿Cuánto tiempo estuvo activa una instalación?



**5. Relación con la aplicación Streamlit**



Los datos de `instalaciones\_scd` son utilizados directamente por:



\- Búsqueda de instalaciones

\- Alta de nuevas instalaciones

\- Edición de instalaciones

\- Consulta de histórico

\- Filtros por estado y fechas

\- Dashboards y KPIs



La aplicación trabaja siempre sobre la \*\*última versión válida\*\*, pero permite consultar el histórico cuando es necesario.



**6. Consideraciones**



\- Las observaciones se gestionan en una tabla independiente para evitar generar versiones innecesarias.

\- Las fechas de vigencia representan el estado real de la instalación, no las ediciones administrativas.

\- El diseño está preparado para ampliaciones futuras (nuevos campos, nuevos estados).



**7. Relación con el TFM**



Este dominio ejemplifica:



\- Integración de sistemas legacy en cloud.

\- Diseño de modelos históricos.

\- Separación clara entre ingestión, curado y explotación.

\- Aplicación práctica de conceptos de Data Engineering.



