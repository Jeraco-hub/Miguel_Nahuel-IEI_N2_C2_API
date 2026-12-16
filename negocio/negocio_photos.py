"""Operaciones de negocio para el recurso photos de JSONPlaceholder."""

import requests
from prettytable import PrettyTable
from auxiliares.urls import photos_url


def _respuesta_exitosa(respuesta):
    return 200 <= respuesta.status_code < 300


def get_photos(tabla: PrettyTable):
    """Carga todas las fotos en la tabla y la devuelve."""
    try:
        respuesta = requests.get(photos_url, timeout=15)
        if _respuesta_exitosa(respuesta) and respuesta.content:
            tabla.field_names = ['Id', 'Id Álbum', 'Título', 'URL', 'Miniatura']
            tabla.max_width = {'Id': 8, 'Id Álbum': 10, 'Título': 30, 'URL': 35, 'Miniatura': 35}
            for photo in respuesta.json():
                tabla.add_row([
                    photo['id'],
                    photo['albumId'],
                    photo['title'],
                    photo['url'],
                    photo['thumbnailUrl']
                ])
        elif _respuesta_exitosa(respuesta):
            print('La API no devolvió fotografías.')
        else:
            print(f'Error HTTP {respuesta.status_code}: No se pudieron obtener las fotografías.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')
    return tabla


def get_photo_by_id(photo_id: int):
    """Obtiene una fotografía por su ID."""
    try:
        respuesta = requests.get(f'{photos_url}/{photo_id}', timeout=10)
        if _respuesta_exitosa(respuesta) and respuesta.content:
            return respuesta.json()
        print(f'Error HTTP {respuesta.status_code}: No se encontró la fotografía {photo_id}.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')
    return None


def post_photos(album_id: int, title: str, url: str, thumbnail_url: str):
    """Crea una nueva fotografía."""
    payload = {
        'albumId': album_id,
        'title': title,
        'url': url,
        'thumbnailUrl': thumbnail_url
    }
    try:
        respuesta = requests.post(photos_url, json=payload, timeout=10)
        if _respuesta_exitosa(respuesta):
            print(f'Fotografía creada con éxito (HTTP {respuesta.status_code}):')
            if respuesta.content:
                print(respuesta.json())
        else:
            print(f'Error HTTP {respuesta.status_code}: No se pudo crear la fotografía.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')


def update_photo(photo_id: int, album_id: int, title: str, url: str, thumbnail_url: str):
    """Actualiza una fotografía existente."""
    payload = {
        'id': photo_id,
        'albumId': album_id,
        'title': title,
        'url': url,
        'thumbnailUrl': thumbnail_url
    }
    try:
        respuesta = requests.put(f'{photos_url}/{photo_id}', json=payload, timeout=10)
        if _respuesta_exitosa(respuesta):
            print(f'Fotografía actualizada con éxito (HTTP {respuesta.status_code}):')
            if respuesta.content:
                print(respuesta.json())
        else:
            print(f'Error HTTP {respuesta.status_code}: No se pudo actualizar la fotografía.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')


def delete_photo(photo_id: int):
    """Elimina una fotografía por su ID."""
    try:
        respuesta = requests.delete(f'{photos_url}/{photo_id}', timeout=10)
        if _respuesta_exitosa(respuesta):
            print(f'Fotografía {photo_id} eliminada con éxito (HTTP {respuesta.status_code}).')
        else:
            print(f'Error HTTP {respuesta.status_code}: No se pudo eliminar la fotografía.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')