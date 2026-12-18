"""Presentación del recurso users (usuarios).

Campos: id, name, username, email, address, phone, website, company.
Los campos address y company son objetos anidados y se solicitan
subcampo por subcampo.
"""

from negocio import negocio_users
from presentacion import comunes

COLUMNAS = ['id', 'name', 'username', 'email', 'phone', 'website']


def consultar_todos():
    usuarios = negocio_users.obtener_todos()
    comunes.mostrar_listado(usuarios, COLUMNAS)


def consultar_por_id():
    id_usuario = comunes.pedir_id('ID del usuario: ')
    usuario = negocio_users.obtener_por_id(id_usuario)
    comunes.mostrar_objeto(usuario)


def crear():
    datos = _solicitar_datos()
    resultado = negocio_users.crear(datos)
    print('Usuario creado (JSONPlaceholder devuelve un ID de ejemplo):')
    comunes.mostrar_objeto(resultado)


def actualizar():
    id_usuario = comunes.pedir_id('ID del usuario a actualizar: ')
    actual = negocio_users.obtener_por_id(id_usuario)
    print('Datos actuales:')
    comunes.mostrar_objeto(actual)
    datos = _solicitar_datos(actual)
    resultado = negocio_users.actualizar(id_usuario, datos)
    print('Usuario actualizado (respuesta de la API):')
    comunes.mostrar_objeto(resultado)


def eliminar():
    id_usuario = comunes.pedir_id('ID del usuario a eliminar: ')
    negocio_users.eliminar(id_usuario)
    print('Usuario eliminado (la API es de demostración: no guarda el cambio).')


def _solicitar_datos(actual=None):
    actual = actual if isinstance(actual, dict) else {}
    direccion = _como_objeto(actual.get('address'))
    geo = _como_objeto(direccion.get('geo'))
    empresa = _como_objeto(actual.get('company'))
    return {
        'name': comunes.pedir_texto('name', actual.get('name')),
        'username': comunes.pedir_texto('username', actual.get('username')),
        'email': comunes.pedir_correo('email', actual.get('email')),
        'address': {
            'street': comunes.pedir_texto('address.street', direccion.get('street')),
            'suite': comunes.pedir_texto('address.suite', direccion.get('suite')),
            'city': comunes.pedir_texto('address.city', direccion.get('city')),
            'zipcode': comunes.pedir_texto(
                'address.zipcode', direccion.get('zipcode')
            ),
            'geo': {
                'lat': comunes.pedir_texto('address.geo.lat', geo.get('lat')),
                'lng': comunes.pedir_texto('address.geo.lng', geo.get('lng')),
            },
        },
        'phone': comunes.pedir_texto('phone', actual.get('phone')),
        'website': comunes.pedir_texto('website', actual.get('website')),
        'company': {
            'name': comunes.pedir_texto('company.name', empresa.get('name')),
            'catchPhrase': comunes.pedir_texto(
                'company.catchPhrase', empresa.get('catchPhrase')
            ),
            'bs': comunes.pedir_texto('company.bs', empresa.get('bs')),
        },
    }


def _como_objeto(valor):
    return valor if isinstance(valor, dict) else {}
