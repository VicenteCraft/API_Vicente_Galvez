"""Operaciones CRUD del recurso users (usuarios).

Campos: id, name, username, email, address, phone, website, company.
Los campos address y company contienen objetos anidados:
  address: street, suite, city, zipcode, geo { lat, lng }
  company: name, catchPhrase, bs
"""

from auxiliares import validaciones
from negocio import api_client

RECURSO = 'users'
LIMITE_ID = 10
CAMPOS = ['name', 'username', 'email', 'address', 'phone', 'website', 'company']


def obtener_todos():
    """GET: devuelve todos los usuarios."""
    return api_client.get_todos(RECURSO)


def obtener_por_id(id_usuario):
    """GET: devuelve el usuario indicado por su ID."""
    id_usuario = validaciones.entero_en_rango(id_usuario, 'ID', 1, LIMITE_ID)
    return api_client.get_por_id(RECURSO, id_usuario)


def crear(datos):
    """POST: crea un usuario con los datos recibidos."""
    return api_client.post(RECURSO, _validar_datos(datos))


def actualizar(id_usuario, datos):
    """PUT: actualiza el usuario indicado por su ID."""
    id_usuario = validaciones.entero_en_rango(id_usuario, 'ID', 1, LIMITE_ID)
    return api_client.put(RECURSO, id_usuario, _validar_datos(datos))


def eliminar(id_usuario):
    """DELETE: elimina el usuario indicado por su ID."""
    id_usuario = validaciones.entero_en_rango(id_usuario, 'ID', 1, LIMITE_ID)
    return api_client.delete(RECURSO, id_usuario)


def _validar_datos(datos):
    datos = validaciones.campos_obligatorios(datos, CAMPOS)
    direccion = validaciones.objeto(datos['address'], 'address')
    empresa = validaciones.objeto(datos['company'], 'company')
    return {
        'name': validaciones.texto_obligatorio(datos['name'], 'name'),
        'username': validaciones.texto_obligatorio(datos['username'], 'username'),
        'email': validaciones.correo(datos['email']),
        'address': _validar_direccion(direccion),
        'phone': validaciones.texto_obligatorio(datos['phone'], 'phone'),
        'website': validaciones.texto_obligatorio(datos['website'], 'website'),
        'company': _validar_empresa(empresa),
    }


def _validar_direccion(direccion):
    geo = validaciones.objeto(direccion.get('geo'), 'address.geo')
    return {
        'street': validaciones.texto_obligatorio(
            direccion.get('street'), 'address.street'
        ),
        'suite': validaciones.texto_obligatorio(
            direccion.get('suite'), 'address.suite'
        ),
        'city': validaciones.texto_obligatorio(direccion.get('city'), 'address.city'),
        'zipcode': validaciones.texto_obligatorio(
            direccion.get('zipcode'), 'address.zipcode'
        ),
        'geo': {
            'lat': validaciones.texto_obligatorio(geo.get('lat'), 'address.geo.lat'),
            'lng': validaciones.texto_obligatorio(geo.get('lng'), 'address.geo.lng'),
        },
    }


def _validar_empresa(empresa):
    return {
        'name': validaciones.texto_obligatorio(
            empresa.get('name'), 'company.name'
        ),
        'catchPhrase': validaciones.texto_obligatorio(
            empresa.get('catchPhrase'), 'company.catchPhrase'
        ),
        'bs': validaciones.texto_obligatorio(empresa.get('bs'), 'company.bs'),
    }
