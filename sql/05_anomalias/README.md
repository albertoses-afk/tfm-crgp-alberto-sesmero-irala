**Objetivo del dominio**



Este módulo gestiona la detección y persistencia de anomalías en la generación energética, a partir de las medidas horarias procesadas previamente.



El objetivo es identificar comportamientos anómalos que puedan indicar:

* Fallos de medición
* Incidencias técnicas en la instalación
* Desviaciones significativas respecto al comportamiento esperado
* Datos inconsistentes o incompletos



Este dominio conecta directamente con el caso de uso de negocio, ya que permite una supervisión proactiva de las instalaciones.



1. **Fuente de datos**



Las anomalías se calculan a partir de:

* La tabla de medidas horarias curadas (SCD)
* La información estructural de las instalaciones



No se trata de una fuente externa, sino de un proceso derivado dentro del pipeline.



**2. Lógica de detección**



La detección de anomalías se implementa mediante un proceso analítico que evalúa, entre otros aspectos:

* Valores energéticos fuera de rango esperado
* Cambios bruscos de comportamiento
* Periodos sin generación cuando debería existir actividad
* Inconsistencias temporales



La lógica de detección está implementada en el módulo de análisis en Python y los resultados se persisten en una tabla dedicada para su explotación posterior.



**3. Modelo de datos**



Las anomalías se almacenan en una tabla específica:



Tabla: anomalias\_generacion



* Contiene el identificador de la instalación (CIL)
* Fecha y hora de la anomalía
* Tipo de anomalía detectada
* Valor observado
* Umbral o referencia utilizada
* Metadatos de carga



Este enfoque permite desacoplar completamente la detección del consumo posterior.



**4. Flujo de procesamiento**



&nbsp;	1. Lectura de medidas horarias desde la tabla SCD

&nbsp;	2. Aplicación de reglas de detección de anomalías

&nbsp;	3. Generación de registros de anomalías

&nbsp;	4. Inserción de resultados en la tabla de anomalías



Este flujo puede ejecutarse de forma periódica o bajo demanda.



**5. Scripts SQL asociados**



08\_creacion\_tabla\_anomalias.sql



La carga de datos se realiza desde procesos Python, no directamente mediante SQL de ingestión.



**6. Uso posterior**



Las anomalías detectadas se utilizan en:

* Página específica de anomalías en la aplicación Streamlit
* Análisis histórico de incidencias
* Apoyo a la toma de decisiones operativas
* Validación de calidad del dato



**7. Consideraciones de diseño**



* Separación clara entre datos de medidas y datos de anomalías
* Persistencia de resultados para trazabilidad
* Diseño extensible a nuevos tipos de anomalías
* Integración directa con la capa de visualización
