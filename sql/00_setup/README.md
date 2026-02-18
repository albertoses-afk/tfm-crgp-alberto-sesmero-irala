**0. Setup inicial del entorno SQL**



Esta carpeta contiene documentación y, en caso necesario, scripts relacionados con la \*\*preparación inicial del entorno de datos\*\* sobre AWS Athena.



Su objetivo es dejar constancia de los requisitos previos necesarios antes de ejecutar el pipeline principal de datos.



1. **Objetivo del setup**



Antes de ejecutar los scripts del pipeline, es necesario asegurar que:



\- Existe la base de datos lógica en Athena.

\- Se dispone de acceso a los buckets de Amazon S3 correspondientes.

\- Se han definido correctamente las ubicaciones de almacenamiento.

\- El motor Iceberg está habilitado para las tablas SCD.



Este paso se considera la **configuración inicial**, no parte del procesamiento recurrente de datos.



**2. Configuración esperada**



El entorno debe contar con:



\- **AWS Athena** configurado y operativo.

\- **Amazon S3** con las siguientes zonas lógicas:

&nbsp; - datos en bruto (raw)

&nbsp; - tablas SCD (curated)

&nbsp; - resultados de consultas

\- Permisos adecuados para:

&nbsp; - crear tablas

&nbsp; - leer datos desde S3

&nbsp; - escribir resultados



**3. Uso de Iceberg**



Las tablas SCD del proyecto utilizan el formato **Apache Iceberg**, lo que permite:



\- gestión eficiente de históricos

\- control de versiones

\- consultas consistentes en el tiempo

\- soporte para actualizaciones y borrados lógicos



La activación de Iceberg se realiza mediante propiedades de tabla en Athena.



**Nota:**

En un entorno productivo, esta fase estaría gestionada mediante infraestructura como código (IaC).  

En el contexto del TFM, se documenta aquí como paso previo necesario para la correcta ejecución del pipeline.



**5. Relación con el resto del proyecto**



Una vez completado este setup, el pipeline definido en las carpetas superiores puede ejecutarse de forma secuencial y repetible, garantizando coherencia en todo el ciclo de vida del dato.



