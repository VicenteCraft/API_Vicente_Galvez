"""Definición de las URLs de los recursos de la API JSONPlaceholder."""

URL_BASE = 'https://jsonplaceholder.typicode.com'

URLS = {
    'posts': '/posts',
    'comments': '/comments',
    'albums': '/albums',
    'photos': '/photos',
    'todos': '/todos',
    'users': '/users',
}


def url_recurso(recurso, id_recurso=None):
    """Construye la URL de un recurso, opcionalmente con su ID."""
    if recurso not in URLS:
        raise ValueError(f'Recurso desconocido: {recurso}.')
    url = f'{URL_BASE}{URLS[recurso]}'
    if id_recurso is not None:
        url = f'{url}/{id_recurso}'
    return url
