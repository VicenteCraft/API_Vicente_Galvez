"""Evaluación 4: aplicación de consola sobre la API JSONPlaceholder.

Inicia el menú principal y deja al usuario en el flujo CRUD de los
recursos disponibles (posts, comments, albums, photos, todos, users).
"""

from presentacion.menu_api import menu_principal


def main():
    print('=== Evaluación 4 - API JSONPlaceholder ===')
    print('JSONPlaceholder es una API de demostración: POST, PUT y DELETE')
    print('responden con ejemplos y no guardan cambios permanentes.')
    try:
        menu_principal()
    except (KeyboardInterrupt, EOFError):
        print('\nSesión finalizada.')
    print('Gracias por utilizar la aplicación.')


if __name__ == '__main__':
    main()
