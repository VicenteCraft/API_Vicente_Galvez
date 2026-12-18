"""Operaciones CRUD del recurso albums (álbumes).

Campos: userId, title.
"""

from auxiliares import validaciones
from negocio import api_client

RECURSO = 'albums'
LIMITE_ID = 100
CAMPOS = ['userId', 'title']


def obtener_todos():
    """GET: devuelve todos los álbumes."""
    return api_client.get_todos(RECURSO)


def obtener_por_id(id_album):
    """GET: devuelve el álbum indicado por su ID."""
    id_album = validaciones.entero_en_rango(id_album, 'ID', 1, LIMITE_ID)
    return api_client.get_por_id(RECURSO, id_album)


def crear(datos):
    """POST: crea un álbum con los datos recibidos."""
    return api_client.post(RECURSO, _validar_datos(datos))


def actualizar(id_album, datos):
    """PUT: actualiza el álbum indicado por su ID."""
    id_album = validaciones.entero_en_rango(id_album, 'ID', 1, LIMITE_ID)
    return api_client.put(RECURSO, id_album, _validar_datos(datos))


def eliminar(id_album):
    """DELETE: elimina el álbum indicado por su ID."""
    id_album = validaciones.entero_en_rango(id_album, 'ID', 1, LIMITE_ID)
    return api_client.delete(RECURSO, id_album)


def _validar_datos(datos):
    datos = validaciones.campos_obligatorios(datos, CAMPOS)
    return {
        'userId': validaciones.entero_positivo(datos['userId'], 'userId'),
        'title': validaciones.texto_obligatorio(datos['title'], 'title'),
    }
