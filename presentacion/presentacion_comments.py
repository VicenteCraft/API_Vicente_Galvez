"""Presentación del recurso comments (comentarios).

Campos: postId, name, email, body.
"""

from negocio import negocio_comments
from presentacion import comunes

COLUMNAS = ['id', 'postId', 'name', 'email', 'body']


def consultar_todos():
    comentarios = negocio_comments.obtener_todos()
    comunes.mostrar_listado(comentarios, COLUMNAS)


def consultar_por_id():
    id_comentario = comunes.pedir_id('ID del comentario: ')
    comentario = negocio_comments.obtener_por_id(id_comentario)
    comunes.mostrar_objeto(comentario)


def crear():
    datos = _solicitar_datos()
    resultado = negocio_comments.crear(datos)
    print('Comentario creado (JSONPlaceholder devuelve un ID de ejemplo):')
    comunes.mostrar_objeto(resultado)


def actualizar():
    id_comentario = comunes.pedir_id('ID del comentario a actualizar: ')
    actual = negocio_comments.obtener_por_id(id_comentario)
    print('Datos actuales:')
    comunes.mostrar_objeto(actual)
    datos = _solicitar_datos(actual)
    resultado = negocio_comments.actualizar(id_comentario, datos)
    print('Comentario actualizado (respuesta de la API):')
    comunes.mostrar_objeto(resultado)


def eliminar():
    id_comentario = comunes.pedir_id('ID del comentario a eliminar: ')
    negocio_comments.eliminar(id_comentario)
    print('Comentario eliminado (la API es de demostración: no guarda el cambio).')


def _solicitar_datos(actual=None):
    actual = actual if isinstance(actual, dict) else {}
    return {
        'postId': comunes.pedir_entero('postId', actual.get('postId')),
        'name': comunes.pedir_texto('name', actual.get('name')),
        'email': comunes.pedir_correo('email', actual.get('email')),
        'body': comunes.pedir_texto('body', actual.get('body')),
    }
