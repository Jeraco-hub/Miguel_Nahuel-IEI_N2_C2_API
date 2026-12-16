"""Operaciones de negocio para el recurso albums de JSONPlaceholder."""

import requests
from prettytable import PrettyTable
from auxiliares.urls import albums_url


def _respuesta_exitosa(respuesta):
    return 200 <= respuesta.status_code < 300


def get_albums(tabla: PrettyTable):
    """Carga todos los álbumes en la tabla y la devuelve."""
    try:
        respuesta = requests.get(albums_url, timeout=10)
        if _respuesta_exitosa(respuesta) and respuesta.content:
            tabla.field_names = ['Id', 'Id Usuario', 'Título']
            tabla.max_width = {'Id': 8, 'Id Usuario': 10, 'Título': 50}
            for album in respuesta.json():
                tabla.add_row([album['id'], album['userId'], album['title']])
        elif _respuesta_exitosa(respuesta):
            print('La API no devolvió álbumes.')
        else:
            print(f'Error HTTP {respuesta.status_code}: No se pudieron obtener los álbumes.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')
    return tabla


def get_album_by_id(album_id: int):
    """Obtiene un álbum por su ID."""
    try:
        respuesta = requests.get(f'{albums_url}/{album_id}', timeout=10)
        if _respuesta_exitosa(respuesta) and respuesta.content:
            return respuesta.json()
        print(f'Error HTTP {respuesta.status_code}: No se encontró el álbum {album_id}.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')
    return None


def post_albums(user_id: int, title: str):
    """Crea un nuevo álbum."""
    payload = {'userId': user_id, 'title': title}
    try:
        respuesta = requests.post(albums_url, json=payload, timeout=10)
        if _respuesta_exitosa(respuesta):
            print(f'Álbum creado con éxito (HTTP {respuesta.status_code}):')
            if respuesta.content:
                print(respuesta.json())
        else:
            print(f'Error HTTP {respuesta.status_code}: No se pudo crear el álbum.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')


def update_album(album_id: int, user_id: int, title: str):
    """Actualiza un álbum existente."""
    payload = {'id': album_id, 'userId': user_id, 'title': title}
    try:
        respuesta = requests.put(f'{albums_url}/{album_id}', json=payload, timeout=10)
        if _respuesta_exitosa(respuesta):
            print(f'Álbum actualizado con éxito (HTTP {respuesta.status_code}):')
            if respuesta.content:
                print(respuesta.json())
        else:
            print(f'Error HTTP {respuesta.status_code}: No se pudo actualizar el álbum.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')


def delete_album(album_id: int):
    """Elimina un álbum por su ID."""
    try:
        respuesta = requests.delete(f'{albums_url}/{album_id}', timeout=10)
        if _respuesta_exitosa(respuesta):
            print(f'Álbum {album_id} eliminado con éxito (HTTP {respuesta.status_code}).')
        else:
            print(f'Error HTTP {respuesta.status_code}: No se pudo eliminar el álbum.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')