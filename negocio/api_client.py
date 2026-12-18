"""Cliente HTTP compartido: envía las solicitudes a JSONPlaceholder
y valida que la respuesta esté en el rango de éxito 2xx."""

import requests

from auxiliares.urls import url_recurso

MINIMO_EXITO = 200
MAXIMO_EXITO = 300  # exclusivo: 200 <= status_code < 300
TIMEOUT_SEGUNDOS = 10


def _solicitud(metodo, recurso, id_recurso=None, datos=None):
    """Ejecuta una solicitud y devuelve el contenido procesado."""
    url = url_recurso(recurso, id_recurso)
    try:
        respuesta = requests.request(
            metodo, url, json=datos, timeout=TIMEOUT_SEGUNDOS
        )
    except requests.RequestException as error:
        raise ValueError(
            f'No fue posible conectar con JSONPlaceholder: {error}'
        ) from None
    _validar_respuesta(respuesta)
    return _contenido(respuesta)


def _validar_respuesta(respuesta):
    if not MINIMO_EXITO <= respuesta.status_code < MAXIMO_EXITO:
        detalle = (respuesta.text or '').strip()[:120]
        mensaje = f'La API respondió HTTP {respuesta.status_code}'
        if detalle:
            mensaje = f'{mensaje}: {detalle}'
        raise ValueError(mensaje)


def _contenido(respuesta):
    if not respuesta.content:
        return {}
    try:
        return respuesta.json()
    except ValueError:
        return respuesta.text


def get_todos(recurso):
    """GET: consulta todos los objetos del recurso."""
    return _solicitud('GET', recurso)


def get_por_id(recurso, id_recurso):
    """GET: consulta un solo objeto por su ID."""
    return _solicitud('GET', recurso, id_recurso)


def post(recurso, datos):
    """POST: crea un objeto y devuelve la respuesta de la API."""
    return _solicitud('POST', recurso, datos=datos)


def put(recurso, id_recurso, datos):
    """PUT: actualiza un objeto por su ID."""
    return _solicitud('PUT', recurso, id_recurso, datos=datos)


def delete(recurso, id_recurso):
    """DELETE: elimina un objeto por su ID."""
    return _solicitud('DELETE', recurso, id_recurso)
