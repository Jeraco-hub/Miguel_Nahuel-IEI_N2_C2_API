"""Operaciones de negocio para el recurso posts de JSONPlaceholder."""

import requests
from prettytable import PrettyTable
from auxiliares.urls import posts_url


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde al rango 2xx."""
    return 200 <= respuesta.status_code < 300


def get_posts(tabla: PrettyTable):
    """Carga todas las publicaciones en la tabla y la devuelve."""
    try:
        respuesta = requests.get(posts_url, timeout=10)
        if _respuesta_exitosa(respuesta) and respuesta.content:
            tabla.field_names = ['Id', 'Id Usuario', 'Título', 'Contenido']
            tabla.max_width = {'Id': 8, 'Id Usuario': 10, 'Título': 30, 'Contenido': 60}
            for post in respuesta.json():
                tabla.add_row([post['id'], post['userId'], post['title'], post['body']])
        elif _respuesta_exitosa(respuesta):
            print('La API no devolvió publicaciones.')
        else:
            print(f'Error HTTP {respuesta.status_code}: No se pudieron obtener las publicaciones.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')
    return tabla


def get_post_by_id(post_id: int):
    """Obtiene y devuelve una publicación por su ID."""
    try:
        respuesta = requests.get(f'{posts_url}/{post_id}', timeout=10)
        if _respuesta_exitosa(respuesta) and respuesta.content:
            return respuesta.json()
        print(f'Error HTTP {respuesta.status_code}: No se encontró la publicación {post_id}.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')
    return None


def post_posts(user_id: int, title: str, body: str):
    """Crea una nueva publicación."""
    payload = {'userId': user_id, 'title': title, 'body': body}
    try:
        respuesta = requests.post(posts_url, json=payload, timeout=10)
        if _respuesta_exitosa(respuesta):
            print(f'Publicación creada con éxito (HTTP {respuesta.status_code}):')
            if respuesta.content:
                print(respuesta.json())
        else:
            print(f'Error HTTP {respuesta.status_code}: No se pudo crear la publicación.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')


def update_post(post_id: int, user_id: int, title: str, body: str):
    """Actualiza una publicación existente por ID."""
    payload = {'id': post_id, 'userId': user_id, 'title': title, 'body': body}
    try:
        respuesta = requests.put(f'{posts_url}/{post_id}', json=payload, timeout=10)
        if _respuesta_exitosa(respuesta):
            print(f'Publicación actualizada con éxito (HTTP {respuesta.status_code}):')
            if respuesta.content:
                print(respuesta.json())
        else:
            print(f'Error HTTP {respuesta.status_code}: No se pudo actualizar la publicación.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')


def delete_post(post_id: int):
    """Elimina una publicación por su ID."""
    try:
        respuesta = requests.delete(f'{posts_url}/{post_id}', timeout=10)
        if _respuesta_exitosa(respuesta):
            print(f'Publicación {post_id} eliminada con éxito (HTTP {respuesta.status_code}).')
        else:
            print(f'Error HTTP {respuesta.status_code}: No se pudo eliminar la publicación.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')