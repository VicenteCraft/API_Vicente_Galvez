"""Operaciones CRUD del recurso todos (tareas).

Campos: userId, title, completed (booleano).
"""

from auxiliares import validaciones
from negocio import api_client

RECURSO = 'todos'
LIMITE_ID = 200
CAMPOS = ['userId', 'title', 'completed']


def obtener_todos():
    """GET: devuelve todas las tareas."""
    return api_client.get_todos(RECURSO)


def obtener_por_id(id_tarea):
    """GET: devuelve la tarea indicada por su ID."""
    id_tarea = validaciones.entero_en_rango(id_tarea, 'ID', 1, LIMITE_ID)
    return api_client.get_por_id(RECURSO, id_tarea)


def crear(datos):
    """POST: crea una tarea con los datos recibidos."""
    return api_client.post(RECURSO, _validar_datos(datos))


def actualizar(id_tarea, datos):
    """PUT: actualiza la tarea indicada por su ID."""
    id_tarea = validaciones.entero_en_rango(id_tarea, 'ID', 1, LIMITE_ID)
    return api_client.put(RECURSO, id_tarea, _validar_datos(datos))


def eliminar(id_tarea):
    """DELETE: elimina la tarea indicada por su ID."""
    id_tarea = validaciones.entero_en_rango(id_tarea, 'ID', 1, LIMITE_ID)
    return api_client.delete(RECURSO, id_tarea)


def _validar_datos(datos):
    datos = validaciones.campos_obligatorios(datos, CAMPOS)
    return {
        'userId': validaciones.entero_positivo(datos['userId'], 'userId'),
        'title': validaciones.texto_obligatorio(datos['title'], 'title'),
        'completed': validaciones.booleano(datos['completed'], 'completed'),
    }
