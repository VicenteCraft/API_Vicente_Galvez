"""Operaciones CRUD del recurso comments (comentarios).

Campos: postId, name, email, body.
"""

from auxiliares import validaciones
from negocio import api_client

RECURSO = 'comments'
LIMITE_ID = 500
CAMPOS = ['postId', 'name', 'email', 'body']


def obtener_todos():
    """GET: devuelve todos los comentarios."""
    return api_client.get_todos(RECURSO)


def obtener_por_id(id_comentario):
    """GET: devuelve el comentario indicado por su ID."""
    id_comentario = validaciones.entero_en_rango(id_comentario, 'ID', 1, LIMITE_ID)
    return api_client.get_por_id(RECURSO, id_comentario)


def crear(datos):
    """POST: crea un comentario con los datos recibidos."""
    return api_client.post(RECURSO, _validar_datos(datos))


def actualizar(id_comentario, datos):
    """PUT: actualiza el comentario indicado por su ID."""
    id_comentario = validaciones.entero_en_rango(id_comentario, 'ID', 1, LIMITE_ID)
    return api_client.put(RECURSO, id_comentario, _validar_datos(datos))


def eliminar(id_comentario):
    """DELETE: elimina el comentario indicado por su ID."""
    id_comentario = validaciones.entero_en_rango(id_comentario, 'ID', 1, LIMITE_ID)
    return api_client.delete(RECURSO, id_comentario)


def _validar_datos(datos):
    datos = validaciones.campos_obligatorios(datos, CAMPOS)
    return {
        'postId': validaciones.entero_positivo(datos['postId'], 'postId'),
        'name': validaciones.texto_obligatorio(datos['name'], 'name'),
        'email': validaciones.correo(datos['email']),
        'body': validaciones.texto_obligatorio(datos['body'], 'body'),
    }
