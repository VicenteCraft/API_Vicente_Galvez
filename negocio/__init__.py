"""Capa de negocio: procesamiento de datos de la API JSONPlaceholder."""

from . import (
    api_client,
    negocio_albums,
    negocio_comments,
    negocio_photos,
    negocio_posts,
    negocio_todos,
    negocio_users,
)

__all__ = [
    'api_client',
    'negocio_albums',
    'negocio_comments',
    'negocio_photos',
    'negocio_posts',
    'negocio_todos',
    'negocio_users',
]
