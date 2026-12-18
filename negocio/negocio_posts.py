"""Operaciones CRUD del recurso posts (publicaciones).

Campos: userId, title, body.
"""

from auxiliares import validaciones
from negocio import api_client

RECURSO = 'posts'
LIMITE_ID = 100
CAMPOS = ['userId', 'title', 'body']


def obtener_todos():
    """GET: devuelve todas las publicaciones."""
    return api_client.get_todos(RECURSO)


def obtener_por_id(id_publicacion):
    """GET: devuelve la publicación indicada por su ID."""
    id_publicacion = validaciones.entero_en_rango(id_publicacion, 'ID', 1, LIMITE_ID)
    return api_client.get_por_id(RECURSO, id_publicacion)


def crear(datos):
    """POST: crea una publicación con los datos recibidos."""
    return api_client.post(RECURSO, _validar_datos(datos))


def actualizar(id_publicacion, datos):
    """PUT: actualiza la publicación indicada por su ID."""
    id_publicacion = validaciones.entero_en_rango(id_publicacion, 'ID', 1, LIMITE_ID)
    return api_client.put(RECURSO, id_publicacion, _validar_datos(datos))


def eliminar(id_publicacion):
    """DELETE: elimina la publicación indicada por su ID."""
    id_publicacion = validaciones.entero_en_rango(id_publicacion, 'ID', 1, LIMITE_ID)
    return api_client.delete(RECURSO, id_publicacion)


def _validar_datos(datos):
    datos = validaciones.campos_obligatorios(datos, CAMPOS)
    return {
        'userId': validaciones.entero_positivo(datos['userId'], 'userId'),
        'title': validaciones.texto_obligatorio(datos['title'], 'title'),
        'body': validaciones.texto_obligatorio(datos['body'], 'body'),
    }
