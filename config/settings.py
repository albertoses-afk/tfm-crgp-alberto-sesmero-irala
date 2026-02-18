# -*- coding: utf-8 -*-

# -----------------------------------------------------------------------------
# CONFIGURACIÓN DE ENTORNO AWS / ATHENA
# -----------------------------------------------------------------------------

# Nombre de la base de datos en Amazon Athena. Se utiliza como contexto por 
# defecto para ejecutar consultas SQL.
ATHENA_DATABASE = "crgp_db"

# Ruta S3 donde Athena almacenará los resultados de las consultas.
# Es obligatorio definir un bucket de salida para la ejecución de queries.
# Debe existir previamente y contar con los permisos adecuados.
ATHENA_OUTPUT = "s3://crgp-tfm-data/athena-results/"

# Región de AWS donde se encuentran desplegados los recursos. Debe coincidir
# con la región del bucket S3 y del catálogo de Athena.
AWS_REGION = "eu-west-1"


