# -*- coding: utf-8 -*-
from services.athena_service import run_query
from datetime import datetime

def guardar_historico(cod_cil, cambios, usuario):
    """
    Registra en la tabla de histórico los cambios realizados
    sobre una instalación.

    :param cod_cil: Identificador único de la instalación.
    :param cambios: Lista de tuplas con el formato:
                    [(campo, valor_anterior, valor_nuevo), ...]
    :param usuario: Usuario que realiza la modificación.
    """
    # Se itera sobre cada cambio detectado en la actualización
    for campo, anterior, nuevo in cambios:
        # Construción de query de inserción
        query = f"""
        INSERT INTO crgp_db.historico_instalaciones
        VALUES (
          '{cod_cil}',
          '{campo}',
          '{str(anterior)}',
          '{str(nuevo)}',
          '{usuario}',
          TIMESTAMP '{datetime.utcnow()}'
        )
        """
        # Ejecución de la query
        run_query(query)


