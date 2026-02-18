#### Diccionario de datos – Medidas cuarto-horarias de generación (medidas\_cuarto\_horarias.csv)





**1. Descripción general**



Este conjunto de datos recoge las medidas energéticas registradas cada 15 minutos asociadas a las instalaciones generadoras del sistema.



Las medidas cuarto-horarias permiten un análisis de mayor granularidad que las horarias y son especialmente útiles para:



* detección temprana de anomalías,
* análisis de comportamiento intradiario,
* validaciones de continuidad y calidad de medida,
* estudios de perfil de generación.



Cada registro representa una medida correspondiente a un intervalo de 15 minutos, identificada por instalación (CIL) y marca temporal.



**2. Identificación temporal y de instalación**



**Campo			Tipo		Descripción**

cil			STRING		Código CIL de la instalación a la que pertenece la medida.

anio			INT		Año de la medida.

mes			INT		Mes de la medida (1–12).

dia			INT		Día del mes de la medida.

hora			INT		Hora del día (1–24).

min			INT		Minuto dentro de la hora (0, 15, 30, 45).

flg\_ver\_inv		INT		Indicador de cambio horario verano/invierno.



**3. Energía medida**



**Campo			Tipo		Descripción**

energia\_ae		DOUBLE		Energía activa exportada durante el cuarto de hora (kWh).

energia\_ai		DOUBLE		Energía activa importada durante el cuarto de hora (kWh).

energia\_reactiva\_c1	DOUBLE		Energía reactiva en cuadrante 1.

energia\_reactiva\_c2	DOUBLE		Energía reactiva en cuadrante 2.

energia\_reactiva\_c3	DOUBLE		Energía reactiva en cuadrante 3.

energia\_reactiva\_c4	DOUBLE		Energía reactiva en cuadrante 4.



Nota:

La separación por cuadrantes permite analizar el comportamiento reactivo del sistema eléctrico en cada intervalo.



**4. Tipo y origen de la medida**



**Campo			Tipo		Descripción**

flg\_tipo\_medida		STRING		Tipo de medida (real, estimada, corregida, etc.).

from\_manual\_file	BOOLEAN		Indica si la medida procede de un fichero cargado manualmente.

comercializadora	INT		Código de la comercializadora asociada a la medida.



**5. Metadatos del fichero de origen**



**Campo			Tipo		Descripción**

filepath		STRING		Ruta en S3 donde se encuentra el fichero origen.

name\_file		STRING		Nombre del fichero que contiene la medida.

year\_file		INT		Año indicado en el nombre del fichero.

month\_file		INT		Mes indicado en el nombre del fichero.

version\_file		INT		Versión del fichero de medidas.

publication\_date	STRING		Fecha de publicación del fichero origen.



**6. Control de carga y trazabilidad**



**Campo			Tipo		Descripción**

load\_date		TIMESTAMP	Fecha y hora de carga de la medida en el sistema.

year			INT		Año de partición lógica en la tabla.

month			INT		Mes de partición lógica.

day			INT		Día de partición lógica.



**7. Emisor de la información**



**Campo			Tipo		Descripción**

emisor			STRING		Identificador del emisor del fichero de medidas.

cod\_emisor		INT		Código numérico del emisor.

