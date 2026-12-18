"""Operaciones CRUD del recurso photos (fotos).

Campos: albumId, id, title, url, thumbnailUrl.
"""

from auxiliares import validaciones
from negocio import api_client

RECURSO = 'photos'
LIMITE_ID = 5000
CAMPOS = ['albumId', 'title', 'url', 'thumbnailUrl']


def obtener_todos():
    """GET: devuelve todas las fotos."""
    return api_client.get_todos(RECURSO)


def obtener_por_id(id_foto):
    """GET: devuelve la foto indicada por su ID."""
    id_foto = validaciones.entero_en_rango(id_foto, 'ID', 1, LIMITE_ID)
    return api_client.get_por_id(RECURSO, id_foto)


def crear(datos):
    """POST: crea una foto con los datos recibidos."""
    return api_client.post(RECURSO, _validar_datos(datos))


def actualizar(id_foto, datos):
    """PUT: actualiza la foto indicada por su ID."""
    id_foto = validaciones.entero_en_rango(id_foto, 'ID', 1, LIMITE_ID)
    return api_client.put(RECURSO, id_foto, _validar_datos(datos))


def eliminar(id_foto):
    """DELETE: elimina la foto indicada por su ID."""
    id_foto = validaciones.entero_en_rango(id_foto, 'ID', 1, LIMITE_ID)
    return api_client.delete(RECURSO, id_foto)


def _validar_datos(datos):
    datos = validaciones.campos_obligatorios(datos, CAMPOS)
    return {
        'albumId': validaciones.entero_positivo(datos['albumId'], 'albumId'),
        'title': validaciones.texto_obligatorio(datos['title'], 'title'),
        'url': validaciones.texto_obligatorio(datos['url'], 'url'),
        'thumbnailUrl': validaciones.texto_obligatorio(
            datos['thumbnailUrl'], 'thumbnailUrl'
        ),
    }
