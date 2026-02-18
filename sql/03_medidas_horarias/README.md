**Objetivo del dominio**



Este módulo gestiona la ingestión, normalización y disponibilización de las medidas horarias de energía asociadas a las instalaciones registradas en el sistema.



Las medidas horarias constituyen una de las principales fuentes de información operativa, siendo utilizadas posteriormente para:

* Análisis exploratorio de generación
* Cálculo de KPIs energéticos
* Detección de anomalías
* Modelos predictivos de generación



1. **Fuente de datos**



Las medidas horarias proceden de ficheros externos depositados en Amazon S3, con las siguientes características generales:

* Granularidad: 1 hora
* Identificación por instalación mediante CIL
* Datos energéticos activos y reactivos
* Metadatos de carga y publicación



Los ficheros se cargan inicialmente en una tabla staging particionada, respetando el esquema original para facilitar la trazabilidad y la validación.



**2. Modelo de datos**



El dominio se estructura siguiendo un patrón Staging → SCD, alineado con el resto del proyecto:

&nbsp;	1. Tabla Staging (medidas\_horarias\_stg)

&nbsp;	   - Refleja fielmente la estructura de los ficheros de entrada

&nbsp;	   - Particionada por año y mes

&nbsp;	   - Permite reprocesos y validaciones previas

&nbsp;	   - No contiene lógica de negocio



&nbsp;	2. Tabla SCD (medidas\_horarias\_scd)

&nbsp;	   - Tabla curada para explotación analítica

&nbsp;	   - Tipado homogéneo y controlado

&nbsp;	   - Relacionada con la tabla de instalaciones mediante el campo cil

&nbsp;	   - Optimizada para consultas analíticas y agregaciones temporales



**3. Flujo de procesamiento**



El flujo de este dominio sigue los siguientes pasos:

&nbsp;	1. Creación de la tabla staging

&nbsp;	2. Reparación de particiones para detectar automáticamente nuevos ficheros en S3

&nbsp;	3. Creación de la tabla SCD

&nbsp;	4. Migración de datos desde staging a SCD, aplicando:

&nbsp;	   - Limpieza de valores

&nbsp;	   - Conversión de tipos

&nbsp;	   - Normalización de fechas y horas



**4. Scripts SQL asociados**



Ejecución recomendada en orden:

&nbsp;	01\_creacion\_tabla\_medidas\_horarias\_staging.sql

&nbsp;	02\_reparar\_particiones\_stg.sql

&nbsp;	03\_creacion\_tabla\_medidas\_horarias\_scd.sql

&nbsp;	04\_migracion\_tabla\_staging\_a\_scd.sql



**5. Uso posterior**



Los datos de esta tabla son utilizados directamente por:

* Procesos de EDA
* Dashboard de KPIs en Streamlit
* Módulo de detección de anomalías
* Modelos de predicción de generación



**6. Consideraciones de diseño**



* Separación clara entre datos crudos y datos curados
* Diseño escalable para grandes volúmenes temporales
* Compatible con cargas periódicas automatizadas
* Enfoque analítico (no transaccional)
