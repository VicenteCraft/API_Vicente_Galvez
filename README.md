# Evaluación 4 – API JSONPlaceholder

Aplicación de consola que consume la API pública de prueba
[JSONPlaceholder](https://jsonplaceholder.typicode.com) y implementa el
flujo CRUD completo (**GET**, **GET por ID**, **POST**, **PUT**, **DELETE**)
para **todos** los grupos de recursos: `posts`, `comments`, `albums`,
`photos`, `todos` y `users`.

> JSONPlaceholder es una API de demostración: `POST`, `PUT` y `DELETE`
> devuelven respuestas de ejemplo, pero los cambios no quedan guardados
> permanentemente.

## Requisitos

- Python 3.10 o superior
- `requests` y `prettytable`

```powershell
python -m pip install -r requirements.txt
```

## Ejecución

Desde **dentro** de la carpeta `eva4`:

```powershell
cd eva4
python main.py
```

## Menú principal

| Opción | Grupo | URL | Campos principales |
| --- | --- | --- | --- |
| 1 | `posts` | `/posts` | userId, title, body |
| 2 | `comments` | `/comments` | postId, id, name, email, body |
| 3 | `albums` | `/albums` | userId, id, title |
| 4 | `photos` | `/photos` | albumId, id, title, url, thumbnailUrl |
| 5 | `todos` | `/todos` | userId, id, title, completed *(booleano)* |
| 6 | `users` | `/users` | id, name, username, email, address, phone, website, company *(objetos anidados)* |

Cada grupo abre un submenú con las mismas 6 opciones:

| Opción | Método HTTP | Operación |
| --- | --- | --- |
| 1 | GET | Consulta y muestra todos los objetos. |
| 2 | GET | Solicita un ID entre 1 y 100 y muestra ese objeto. |
| 3 | POST | Solicita los datos y crea un objeto de prueba. |
| 4 | PUT | Solicita los datos y actualiza un objeto de prueba (ID entre 1 y 100). |
| 5 | DELETE | Solicita el ID y elimina un objeto de prueba. |
| 6 | — | Sale del submenú. |

## Estructura

```text
eva4/
├── main.py                     # Inicio de la aplicación
├── requirements.txt
├── auxiliares/
│   ├── urls.py                 # URLs de los recursos de la API
│   ├── menus.py                # Opciones numéricas de los menús
│   └── validaciones.py         # Validación de datos
├── negocio/
│   ├── api_client.py           # Solicitudes HTTP y validación del rango 2xx
│   ├── negocio_posts.py        # Un módulo CRUD por recurso
│   ├── negocio_comments.py
│   ├── negocio_albums.py
│   ├── negocio_photos.py
│   ├── negocio_todos.py
│   └── negocio_users.py
└── presentacion/
    ├── menu_api.py             # Menú principal y submenús
    ├── comunes.py              # Pedir datos y mostrar resultados
    ├── presentacion_posts.py   # Un módulo de presentación por recurso
    ├── presentacion_comments.py
    ├── presentacion_albums.py
    ├── presentacion_photos.py
    ├── presentacion_todos.py
    └── presentacion_users.py
```

## Criterios técnicos

- Toda respuesta se considera exitosa si `200 <= status_code < 300`
  (GET/PUT responden 200, POST responde 201).
- Los IDs se validan entre 1 y 100 antes de enviar la solicitud.
- `todos.completed` se envía como valor booleano real (`true`/`false`).
- `users.address` y `users.company` se construyen como objetos anidados,
  incluido `address.geo` con `lat` y `lng`.
- Los errores de la API, de red y de validación se muestran como mensajes
  amigables sin interrumpir la aplicación.
