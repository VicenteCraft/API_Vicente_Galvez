"""Presentación del recurso photos (fotos).

Campos: albumId, title, url, thumbnailUrl.
"""

from negocio import negocio_photos
from presentacion import comunes

COLUMNAS = ['id', 'albumId', 'title', 'url', 'thumbnailUrl']


def consultar_todos():
    fotos = negocio_photos.obtener_todos()
    comunes.mostrar_listado(fotos, COLUMNAS)


def consultar_por_id():
    id_foto = comunes.pedir_id('ID de la foto: ')
    foto = negocio_photos.obtener_por_id(id_foto)
    comunes.mostrar_objeto(foto)


def crear():
    datos = _solicitar_datos()
    resultado = negocio_photos.crear(datos)
    print('Foto creada (JSONPlaceholder devuelve un ID de ejemplo):')
    comunes.mostrar_objeto(resultado)


def actualizar():
    id_foto = comunes.pedir_id('ID de la foto a actualizar: ')
    actual = negocio_photos.obtener_por_id(id_foto)
    print('Datos actuales:')
    comunes.mostrar_objeto(actual)
    datos = _solicitar_datos(actual)
    resultado = negocio_photos.actualizar(id_foto, datos)
    print('Foto actualizada (respuesta de la API):')
    comunes.mostrar_objeto(resultado)


def eliminar():
    id_foto = comunes.pedir_id('ID de la foto a eliminar: ')
    negocio_photos.eliminar(id_foto)
    print('Foto eliminada (la API es de demostración: no guarda el cambio).')


def _solicitar_datos(actual=None):
    actual = actual if isinstance(actual, dict) else {}
    return {
        'albumId': comunes.pedir_entero('albumId', actual.get('albumId')),
        'title': comunes.pedir_texto('title', actual.get('title')),
        'url': comunes.pedir_texto('url', actual.get('url')),
        'thumbnailUrl': comunes.pedir_texto(
            'thumbnailUrl', actual.get('thumbnailUrl')
        ),
    }
