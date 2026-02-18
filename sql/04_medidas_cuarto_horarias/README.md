**Objetivo del dominio**



Este módulo gestiona la ingestión y explotación de las medidas cuarto-horarias, que proporcionan una visión más granular del comportamiento energético de las instalaciones.



Estas medidas permiten:

* Análisis detallado de perfiles de generación
* Identificación de picos y patrones intrahorarios
* Comparativas entre granularidades horaria y cuarto-horaria
* Soporte a análisis avanzados y detección fina de anomalías



1. **Fuente de datos**



Las medidas cuarto-horarias se reciben en ficheros independientes de las medidas horarias, con las siguientes características:

* Granularidad: 15 minutos
* Asociación directa a una instalación mediante cil
* Mayor volumen de datos
* Información energética detallada por intervalo



**2. Modelo de datos**



Al igual que el resto del proyecto, este dominio sigue el patrón Staging → SCD:

&nbsp;	1. Tabla Staging (medidas\_cuarto\_horarias\_stg)

&nbsp;	   - Almacena los datos tal y como llegan desde origen

&nbsp;	   - Particionada para optimizar cargas y consultas

&nbsp;	   - Permite reprocesos completos sin pérdida de información



&nbsp;	2. Tabla SCD (medidas\_cuarto\_horarias\_scd)

&nbsp;	   - Datos normalizados y tipados

&nbsp;	   - Preparados para explotación analítica

&nbsp;	   - Relación directa con instalaciones

&nbsp;	   - Optimizada para agregaciones temporales



**3. Flujo de procesamiento**



El procesamiento se realiza siguiendo los pasos:

&nbsp;	1. Creación de la tabla staging

&nbsp;	2. Reparación de particiones

&nbsp;	3. Creación de la tabla SCD

&nbsp;	4. Migración y normalización de datos



Este enfoque permite desacoplar completamente la ingestión del uso analítico.



**4. Scripts SQL asociados**



Orden de ejecución recomendado:

&nbsp;	01\_creacion\_tabla\_medidas\_cuarto\_horarias\_stg.sql

&nbsp;	02\_reparar\_particiones\_stg.sql

&nbsp;	03\_creacion\_tabla\_medidas\_cuarto\_horarias\_scd.sql

&nbsp;	04\_migracion\_tabla\_staging\_a\_scd.sql



**5. Uso posterior**



Las medidas cuarto-horarias se utilizan principalmente para:

* Análisis exploratorio detallado
* Estudios de comportamiento intradía
* Validación de medidas horarias agregadas
* Apoyo a la detección de anomalías energéticas



**6. Consideraciones de diseño**



* Gestión eficiente de grandes volúmenes de datos
* Separación clara entre ingestión y explotación
* Coherencia con el resto del pipeline del proyecto
* Preparado para automatización y escalado
