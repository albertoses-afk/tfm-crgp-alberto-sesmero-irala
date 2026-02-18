**Objetivo del dominio**



Este módulo gestiona la seguridad básica de acceso a la aplicación, mediante el control de usuarios, roles y estados de activación.



Aunque no se trata de un sistema de seguridad empresarial completo, permite:

* Controlar el acceso a la aplicación
* Diferenciar roles de usuario
* Auditar la creación de cuentas
* Restringir el acceso a usuarios activos



Su inclusión aporta realismo y completitud a la solución presentada en el TFM.



1. **Modelo de datos**



Tabla: usuarios\_app



Campos principales:

* username: identificador único del usuario
* password\_hash: contraseña cifrada
* rol: rol funcional del usuario
* activo: indica si el usuario puede acceder
* fecha\_creacion: timestamp de alta
* creado\_por: usuario o sistema que creó la cuenta



La tabla se almacena en formato Iceberg, alineada con el resto del proyecto.



**2. Creación de la tabla**



La tabla se crea mediante un script SQL dedicado:



&nbsp;	01\_creacion\_tabla\_usuarios.sql



El almacenamiento se realiza en S3, manteniendo consistencia con el resto de dominios.



**3. Gestión de usuarios**



El alta de usuarios se realiza mediante inserciones controladas.



Ejemplo de usuario administrador inicial:

* Usuario: admin
* Rol: ADMIN
* Estado: activo
* Contraseña almacenada como hash



Este usuario permite:

* Acceso completo a la aplicación
* Gestión funcional del sistema
* Operación inicial sin dependencias externas



**4. Integración con la aplicación**



La tabla de usuarios es consumida por el servicio de autenticación de la aplicación Streamlit:

* Validación de credenciales
* Comprobación de rol
* Control de acceso a funcionalidades



No se expone directamente en la interfaz de usuario.



**5. Consideraciones de diseño**



* Separación entre seguridad y lógica de negocio
* Contraseñas almacenadas de forma segura (hash)
* Diseño simple pero funcional
* Fácil extensión futura (más roles, auditoría, etc.)
