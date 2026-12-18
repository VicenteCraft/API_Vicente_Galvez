"""Presentación del recurso posts (publicaciones).

Modelo de referencia para el resto de los recursos: solicita los datos
al usuario, presenta los resultados y delega en la capa de negocio.
"""

from negocio import negocio_posts
from presentacion import comunes

COLUMNAS = ['id', 'userId', 'title', 'body']


def consultar_todos():
    publicaciones = negocio_posts.obtener_todos()
    comunes.mostrar_listado(publicaciones, COLUMNAS)


def consultar_por_id():
    id_publicacion = comunes.pedir_id('ID de la publicación: ')
    publicacion = negocio_posts.obtener_por_id(id_publicacion)
    comunes.mostrar_objeto(publicacion)


def crear():
    datos = _solicitar_datos()
    resultado = negocio_posts.crear(datos)
    print('Publicación creada (JSONPlaceholder devuelve un ID de ejemplo):')
    comunes.mostrar_objeto(resultado)


def actualizar():
    id_publicacion = comunes.pedir_id('ID de la publicación a actualizar: ')
    actual = negocio_posts.obtener_por_id(id_publicacion)
    print('Datos actuales:')
    comunes.mostrar_objeto(actual)
    datos = _solicitar_datos(actual)
    resultado = negocio_posts.actualizar(id_publicacion, datos)
    print('Publicación actualizada (respuesta de la API):')
    comunes.mostrar_objeto(resultado)


def eliminar():
    id_publicacion = comunes.pedir_id('ID de la publicación a eliminar: ')
    negocio_posts.eliminar(id_publicacion)
    print('Publicación eliminada (la API es de demostración: no guarda el cambio).')


def _solicitar_datos(actual=None):
    actual = actual if isinstance(actual, dict) else {}
    return {
        'userId': comunes.pedir_entero('userId', actual.get('userId')),
        'title': comunes.pedir_texto('title', actual.get('title')),
        'body': comunes.pedir_texto('body', actual.get('body')),
    }
