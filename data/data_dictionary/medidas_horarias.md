#### Diccionario de datos – Medidas horarias de generación (medidas\_horarias.csv)





**1. Descripción general**



Este conjunto de datos contiene las medidas horarias de energía eléctrica asociadas a las instalaciones generadoras del sistema.



Cada registro representa una medida energética correspondiente a una hora concreta, vinculada a una instalación mediante el código CIL.

Estas medidas se utilizan para:



* análisis exploratorio de generación,
* cálculo de KPIs energéticos,
* detección de anomalías,
* validaciones de coherencia frente a la potencia instalada.



Los datos proceden de ficheros operativos y se integran en el pipeline mediante un proceso de ingesta y carga histórica.



**2. Identificación temporal y de instalación**



**Campo			Tipo		Descripción**

cil			STRING		Código CIL de la instalación a la que pertenece la medida.

anio			INT		Año de la medida.

mes			INT		Mes de la medida (1–12).

dia			INT		Día del mes de la medida.

hora			INT		Hora del día (1–24).

flg\_ver\_inv		INT		Indicador de cambio horario verano/invierno.



**3. Energía medida**



**Campo			Tipo		Descripción**

energia\_activa		DOUBLE		Energía activa generada durante la hora (kWh).

energia\_reactiva\_c2	DOUBLE		Energía reactiva en cuadrante 2.

energia\_reactiva\_c3	DOUBLE		Energía reactiva en cuadrante 3.



Nota:

La energía activa representa la energía útil generada, mientras que la energía reactiva está asociada a efectos electromagnéticos del sistema eléctrico.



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

cod\_emisor		INT		Código numérico del emisor

