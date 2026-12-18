"""Presentación del recurso albums (álbumes).

Campos: userId, title.
"""

from negocio import negocio_albums
from presentacion import comunes

COLUMNAS = ['id', 'userId', 'title']


def consultar_todos():
    albumes = negocio_albums.obtener_todos()
    comunes.mostrar_listado(albumes, COLUMNAS)


def consultar_por_id():
    id_album = comunes.pedir_id('ID del álbum: ')
    album = negocio_albums.obtener_por_id(id_album)
    comunes.mostrar_objeto(album)


def crear():
    datos = _solicitar_datos()
    resultado = negocio_albums.crear(datos)
    print('Álbum creado (JSONPlaceholder devuelve un ID de ejemplo):')
    comunes.mostrar_objeto(resultado)


def actualizar():
    id_album = comunes.pedir_id('ID del álbum a actualizar: ')
    actual = negocio_albums.obtener_por_id(id_album)
    print('Datos actuales:')
    comunes.mostrar_objeto(actual)
    datos = _solicitar_datos(actual)
    resultado = negocio_albums.actualizar(id_album, datos)
    print('Álbum actualizado (respuesta de la API):')
    comunes.mostrar_objeto(resultado)


def eliminar():
    id_album = comunes.pedir_id('ID del álbum a eliminar: ')
    negocio_albums.eliminar(id_album)
    print('Álbum eliminado (la API es de demostración: no guarda el cambio).')


def _solicitar_datos(actual=None):
    actual = actual if isinstance(actual, dict) else {}
    return {
        'userId': comunes.pedir_entero('userId', actual.get('userId')),
        'title': comunes.pedir_texto('title', actual.get('title')),
    }
