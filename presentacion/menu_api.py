"""Menú principal de la API y submenús de cada recurso.

Muestra el menú principal (grupos de la API) y, para cada grupo, el
submenú de operaciones CRUD con el patrón definido en menu_posts.
"""

from auxiliares.menus import OPCIONES_PRINCIPALES, OPCIONES_SUBMENU
from presentacion import comunes
from presentacion import (
    presentacion_albums,
    presentacion_comments,
    presentacion_photos,
    presentacion_posts,
    presentacion_todos,
    presentacion_users,
)

# Función de presentación asociada a cada opción del submenú.
ACCIONES = {
    '1': 'consultar_todos',
    '2': 'consultar_por_id',
    '3': 'crear',
    '4': 'actualizar',
    '5': 'eliminar',
}

MODULOS = {
    'posts': presentacion_posts,
    'comments': presentacion_comments,
    'albums': presentacion_albums,
    'photos': presentacion_photos,
    'todos': presentacion_todos,
    'users': presentacion_users,
}


def menu_principal():
    """Menú principal: permite seleccionar el grupo de recursos de la API."""
    while True:
        print('\n=== API JSONPlaceholder - Seleccione un grupo ===')
        for clave, (recurso, etiqueta) in OPCIONES_PRINCIPALES.items():
            print(f'[{clave}] {etiqueta}')
        print('[0] Salir')
        opcion = input('Seleccione una opción: ').strip()
        if opcion == '0':
            return
        if opcion in OPCIONES_PRINCIPALES:
            recurso = OPCIONES_PRINCIPALES[opcion][0]
            SUBMENUS[recurso]()
        else:
            print('Opción no válida.')


def menu_posts():
    """Submenú de publicaciones (modelo del resto de los submenús)."""
    abrir_submenu('posts')


def menu_comments():
    """Submenú de comentarios."""
    abrir_submenu('comments')


def menu_albums():
    """Submenú de álbumes."""
    abrir_submenu('albums')


def menu_photos():
    """Submenú de fotos."""
    abrir_submenu('photos')


def menu_todos():
    """Submenú de tareas."""
    abrir_submenu('todos')


def menu_users():
    """Submenú de usuarios."""
    abrir_submenu('users')


SUBMENUS = {
    'posts': menu_posts,
    'comments': menu_comments,
    'albums': menu_albums,
    'photos': menu_photos,
    'todos': menu_todos,
    'users': menu_users,
}


def abrir_submenu(recurso):
    """Submenú CRUD genérico para el recurso indicado."""
    modulo = MODULOS[recurso]
    while True:
        print(f'\n--- Submenú {recurso} ---')
        for clave, etiqueta in OPCIONES_SUBMENU.items():
            print(f'[{clave}] {etiqueta}')
        opcion = input('Seleccione una opción: ').strip()
        if opcion == '6':
            return
        if opcion in ACCIONES:
            comunes.ejecutar(getattr(modulo, ACCIONES[opcion]))
        else:
            print('Opción no válida.')
