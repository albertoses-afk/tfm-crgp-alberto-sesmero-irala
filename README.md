**TFM – Diseño e implementación de un pipeline de datos en entorno cloud para la gestión histórica y la explotación analítica de instalaciones energéticas**



**1. Descripción general del proyecto**



Este repositorio contiene el código desarrollado para el Trabajo Fin de Máster, cuyo objetivo es el diseño e implementación de un pipeline de datos completo (end-to-end) orientado a la preparación, almacenamiento y explotación de información de instalaciones energéticas y sus medidas de generación.



La solución integra diferentes fuentes de datos heterogéneas, las transforma y las deja disponibles en un modelo analítico preparado para su explotación mediante:



* consultas analíticas,
* análisis exploratorio de datos (EDA),
* detección de anomalías,
* visualización de KPIs,
* y una aplicación interactiva desarrollada en Streamlit.



El enfoque del proyecto se sitúa en un perfil de Data Engineer, incorporando buenas prácticas de modelado histórico (SCD Tipo 2), separación por capas, reutilización de servicios y uso de tecnologías cloud.





**2. Caso de uso de negocio**



El proyecto simula un escenario real de una compañía del sector energético que necesita:



* Centralizar información de instalaciones procedente de sistemas legacy (Access).
* Gestionar medidas horarias y cuarto-horarias de generación eléctrica.
* Mantener un histórico fiable de cambios en las instalaciones (titularidad, estado, características técnicas).
* Detectar anomalías en la generación energética.
* Facilitar la explotación de datos a usuarios de negocio mediante una interfaz sencilla.



La propuesta desarrollada mejora alternativas tradicionales (ficheros planos, consultas manuales, herramientas ofimáticas) al proporcionar:



* Trazabilidad histórica completa.
* Automatización del procesamiento de datos.
* Acceso centralizado y controlado a la información.
* Capacidades analíticas y de visualización integradas.



**3. Arquitectura de la solución**



La arquitectura se apoya en un entorno cloud basado en AWS y se estructura en las siguientes capas:



* Ingestión: carga de datos desde ficheros CSV (instalaciones y medidas).
* Staging: tablas intermedias en AWS Athena para validación y normalización.
* Modelo analítico: tabla principal de instalaciones con histórico (Slowly Changing Dimension Tipo 2).
* Explotación:

 	- consultas SQL analíticas,

 	- análisis en Python,

 	- aplicación Streamlit.



Tecnologías principales utilizadas:



* AWS S3
* AWS Athena
* Python
* Pandas / NumPy
* Streamlit
* SQL (Athena)
* Jupyter Notebook



**4. Estructura del repositorio**



tfm-crgp/

│

├─ app.py                         # Aplicación principal Streamlit

├─ requirements.txt               # Dependencias del proyecto

├─ README.md                      # README principal del repositorio

│

├─ .streamlit/

│   └─ config.toml                # Configuración de Streamlit

│

├─ assets/

│   ├─ logo\_Naturgy\_ppl.png

│   └─ style.css                  # Estilos visuales de la app

│

├─ analysis/                      # Análisis y modelos

│   ├─ eda\_instalaciones\_y\_medidas.ipynb

│   ├─ detectar\_anomalias\_horarias.py

│   ├─ modelo\_prediccion\_generacion.py

│   ├─ modelo\_prediccion\_generacion\_avanzado.py

│   └─ modelo\_prediccion\_generacion\_instalacion\_ES002200000CCCCCCCCS1F001.py

│

├─ pages/                         # Páginas de la app Streamlit

│   ├─ 0\_login.py

│   ├─ 1\_busqueda.py

│   ├─ 2\_ficha\_instalacion.py

│   ├─ 3\_editar\_instalacion.py

│   ├─ 4\_alta\_instalacion.py

│   ├─ 5\_dashboard\_kpis.py

│   ├─ 6\_anomalias.py

│   ├─ 7\_historico\_instalacion.py

│   └─ 8\_busqueda\_por\_fechas.py

│

├─ services/                      # Servicios reutilizables

│   ├─ athena\_service.py          # Ejecución de queries en Athena

│   ├─ auth\_service.py            # Autenticación de usuarios

│   └─ historico\_service.py       # Lógica de historificación

│

├─ sql/                           # Código SQL ejecutado en Athena

│   ├─ README.md                  # Visión general del SQL del proyecto

│   │

│   ├─ 00\_setup/                  # Preparación del entorno

│   │   ├─ 00\_creacion\_db.sql

│   │   └─ README.md

│   │

│   ├─ 01\_instalaciones/           # Dominio instalaciones

│   │   ├─ 01\_creacion\_tabla\_instalaciones\_staging.sql

│   │   ├─ 02\_creacion\_tabla\_instalaciones\_scd.sql

│   │   ├─ 03\_insert\_instalaciones\_scd.sql

│   │   └─ README.md

│   │

│   ├─ 02\_seguridad/               # Usuarios y seguridad

│   │   ├─ 01\_creacion\_tabla\_usuarios.sql

│   │   └─ README.md

│   │

│   ├─ 03\_medidas\_horarias/        # Medidas horarias

│   │   ├─ 01\_creacion\_tabla\_medidas\_horarias\_staging.sql

│   │   ├─ 02\_reparar\_particiones\_stg.sql

│   │   ├─ 03\_creacion\_tabla\_medidas\_horarias\_scd.sql

│   │   ├─ 04\_migracion\_tabla\_staging\_a\_scd.sql

│   │   ├─ 05\_union\_medidas\_horarias\_diarias\_por\_cil.sql

│   │   └─ README.md

│   │

│   ├─ 04\_medidas\_cuarto\_horarias/ # Medidas cuarto-horarias

│   │   ├─ 01\_creacion\_tabla\_medidas\_cuarto\_horarias\_stg.sql

│   │   ├─ 02\_reparar\_particiones\_stg.sql

│   │   ├─ 03\_creacion\_tabla\_medidas\_cuarto\_horarias\_scd.sql

│   │   ├─ 04\_migracion\_tabla\_staging\_a\_scd.sql

│   │   ├─ 05\_union\_medidas\_cuarto\_horarias\_diarias\_por\_cil.sql

│   │   └─ README.md

│   │

│   ├─ 05\_anomalias/               # Detección de anomalías

│   │   ├─ 01\_creacion\_tabla\_anomalias.sql

│   │   ├─ 02\_reparacion\_particiones.sql

│   │   └─ README.md

│   │

│   └─ 06\_consultas\_explotacion/   # Queries analíticas

│       └─ 01\_consultas\_explotacion.sql

│

└─ data/

    ├─ data\_dictionary/		   # Descripción de las fuentes de datos

    │   ├─ instalaciones\_access.md

    │   ├─ medidas\_horarias.md

    │   └─ medidas\_cuarto\_horarias.md

    │

    ├─ access/

    │   └─ instalaciones\_access.csv

    │

    ├─ mhcil/

    │   └─ Medidas\_horarias.csv

    │

    └─ mcilqh/

        └─ Medidas\_cuarto\_horarias.csv



**5. Modelo de datos**



El modelo principal se basa en una tabla de instalaciones con gestión histórica mediante Slowly Changing Dimensions (SCD Tipo 2), lo que permite:



* Conservar todas las versiones de una instalación.
* Distinguir entre estado activo e histórico.
* Separar fechas de vigencia funcional de las fechas técnicas de modificación del registro.



Las medidas energéticas (horarias y cuarto-horarias) se almacenan en tablas independientes, relacionadas mediante el identificador de instalación (CIL).



**6. Análisis y explotación de datos**



El proyecto incluye:



* EDA sobre instalaciones y medidas:

 	- distribución temporal,

 	- calidad de datos,

 	- análisis por municipio,

 	- relación potencia–generación.



* Detección de anomalías en medidas horarias.
* KPIs operativos visualizados en dashboard.
* Búsquedas avanzadas:

 	- por estado,

 	- por fechas de vigencia,

 	- por municipio.



* Gestión completa de instalaciones:

 	- alta,

 	- edición,

 	- histórico.



Todo ello accesible desde una aplicación Streamlit multipágina.



**7. Ejecución de la aplicación**



Instalar dependencias:



pip install -r requirements.txt





Lanzar la aplicación:



streamlit run app.py





Es necesario disponer de credenciales válidas para acceder a AWS Athena y S3.



**8. Alcance y limitacione**s



La solución es completamente funcional de extremo a extremo, aunque no pretende ser un producto industrializado. El objetivo es demostrar:



* diseño correcto de un pipeline de datos,
* integración de múltiples fuentes,
* explotación analítica real,
* y uso coherente de tecnologías cloud.



**9. Autor**



Trabajo Fin de Máster – Máster en Big Data, Data Science \& Inteligencia Artificial

Autor: Alberto Sesmero Irala

Curso: 2025 - 2026

