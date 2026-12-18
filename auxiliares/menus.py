"""Opciones numéricas de los menús de la aplicación."""

# Menú principal: recurso de la API y su etiqueta.
OPCIONES_PRINCIPALES = {
    '1': ('posts', 'Publicaciones (posts)'),
    '2': ('comments', 'Comentarios (comments)'),
    '3': ('albums', 'Álbumes (albums)'),
    '4': ('photos', 'Fotos (photos)'),
    '5': ('todos', 'Tareas (todos)'),
    '6': ('users', 'Usuarios (users)'),
}

# Submenú común a todos los recursos (patrón de menu_posts).
OPCIONES_SUBMENU = {
    '1': 'GET    - Consultar todos',
    '2': 'GET    - Consultar por ID',
    '3': 'POST   - Crear',
    '4': 'PUT    - Actualizar',
    '5': 'DELETE - Eliminar',
    '6': 'Salir del submenú',
}
