"""Presentación del recurso todos (tareas).

Campos: userId, title, completed (booleano).
"""

from negocio import negocio_todos
from presentacion import comunes

COLUMNAS = ['id', 'userId', 'title', 'completed']


def consultar_todos():
    tareas = negocio_todos.obtener_todos()
    comunes.mostrar_listado(tareas, COLUMNAS)


def consultar_por_id():
    id_tarea = comunes.pedir_id('ID de la tarea: ')
    tarea = negocio_todos.obtener_por_id(id_tarea)
    comunes.mostrar_objeto(tarea)


def crear():
    datos = _solicitar_datos()
    resultado = negocio_todos.crear(datos)
    print('Tarea creada (JSONPlaceholder devuelve un ID de ejemplo):')
    comunes.mostrar_objeto(resultado)


def actualizar():
    id_tarea = comunes.pedir_id('ID de la tarea a actualizar: ')
    actual = negocio_todos.obtener_por_id(id_tarea)
    print('Datos actuales:')
    comunes.mostrar_objeto(actual)
    datos = _solicitar_datos(actual)
    resultado = negocio_todos.actualizar(id_tarea, datos)
    print('Tarea actualizada (respuesta de la API):')
    comunes.mostrar_objeto(resultado)


def eliminar():
    id_tarea = comunes.pedir_id('ID de la tarea a eliminar: ')
    negocio_todos.eliminar(id_tarea)
    print('Tarea eliminada (la API es de demostración: no guarda el cambio).')


def _solicitar_datos(actual=None):
    actual = actual if isinstance(actual, dict) else {}
    return {
        'userId': comunes.pedir_entero('userId', actual.get('userId')),
        'title': comunes.pedir_texto('title', actual.get('title')),
        'completed': comunes.pedir_booleano('completed', actual.get('completed')),
    }
