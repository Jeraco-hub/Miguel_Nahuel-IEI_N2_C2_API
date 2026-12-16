"""Operaciones de negocio para el recurso comments de JSONPlaceholder."""

import requests
from prettytable import PrettyTable
from auxiliares.urls import comments_url


def _respuesta_exitosa(respuesta):
    return 200 <= respuesta.status_code < 300


def get_comments(tabla: PrettyTable):
    """Carga todos los comentarios en la tabla y la devuelve."""
    try:
        respuesta = requests.get(comments_url, timeout=10)
        if _respuesta_exitosa(respuesta) and respuesta.content:
            tabla.field_names = ['Id', 'Id Post', 'Nombre', 'Correo', 'Comentario']
            tabla.max_width = {'Id': 6, 'Id Post': 8, 'Nombre': 25, 'Correo': 25, 'Comentario': 50}
            for c in respuesta.json():
                tabla.add_row([c['id'], c['postId'], c['name'], c['email'], c['body']])
        elif _respuesta_exitosa(respuesta):
            print('La API no devolvió comentarios.')
        else:
            print(f'Error HTTP {respuesta.status_code}: No se pudieron obtener los comentarios.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')
    return tabla


def get_comment_by_id(comment_id: int):
    """Obtiene un comentario por su ID."""
    try:
        respuesta = requests.get(f'{comments_url}/{comment_id}', timeout=10)
        if _respuesta_exitosa(respuesta) and respuesta.content:
            return respuesta.json()
        print(f'Error HTTP {respuesta.status_code}: No se encontró el comentario {comment_id}.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')
    return None


def post_comments(post_id: int, name: str, email: str, body: str):
    """Crea un nuevo comentario."""
    payload = {'postId': post_id, 'name': name, 'email': email, 'body': body}
    try:
        respuesta = requests.post(comments_url, json=payload, timeout=10)
        if _respuesta_exitosa(respuesta):
            print(f'Comentario creado con éxito (HTTP {respuesta.status_code}):')
            if respuesta.content:
                print(respuesta.json())
        else:
            print(f'Error HTTP {respuesta.status_code}: No se pudo crear el comentario.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')


def update_comment(comment_id: int, post_id: int, name: str, email: str, body: str):
    """Actualiza un comentario existente."""
    payload = {'id': comment_id, 'postId': post_id, 'name': name, 'email': email, 'body': body}
    try:
        respuesta = requests.put(f'{comments_url}/{comment_id}', json=payload, timeout=10)
        if _respuesta_exitosa(respuesta):
            print(f'Comentario actualizado con éxito (HTTP {respuesta.status_code}):')
            if respuesta.content:
                print(respuesta.json())
        else:
            print(f'Error HTTP {respuesta.status_code}: No se pudo actualizar el comentario.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')


def delete_comment(comment_id: int):
    """Elimina un comentario por su ID."""
    try:
        respuesta = requests.delete(f'{comments_url}/{comment_id}', timeout=10)
        if _respuesta_exitosa(respuesta):
            print(f'Comentario {comment_id} eliminado con éxito (HTTP {respuesta.status_code}).')
        else:
            print(f'Error HTTP {respuesta.status_code}: No se pudo eliminar el comentario.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')