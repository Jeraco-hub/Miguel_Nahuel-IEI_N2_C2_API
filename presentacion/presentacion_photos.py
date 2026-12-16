"""Interfaz de usuario para el recurso photos."""

from prettytable import PrettyTable, HRuleStyle
from auxiliares import solicitar_entero, solicitar_entero_rango, solicitar_texto
from negocio import get_photos, get_photo_by_id, post_photos, update_photo, delete_photo


def obtener_photos():
    print("Cargando fotografías desde la API (5000 registros, puede tardar unos segundos)...")
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla = get_photos(tabla)
    if len(tabla.rows) > 0:
        print(tabla)


def obtener_photo_por_id():
    id_photo = solicitar_entero_rango('Ingrese ID de la fotografía [1-5000]: ', 1, 5000)
    photo = get_photo_by_id(id_photo)
    if photo is None:
        return
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Id Álbum', 'Título', 'URL', 'Miniatura']
    tabla.max_width = {'Título': 30, 'URL': 40, 'Miniatura': 40}
    tabla.add_row([photo['id'], photo['albumId'], photo['title'], photo['url'], photo['thumbnailUrl']])
    print(tabla)


def crear_photo():
    album_id = solicitar_entero_rango('Ingrese ID del álbum [1-100]: ', 1, 100)
    titulo = solicitar_texto('Título de la fotografía: ')
    url = solicitar_texto('URL de la fotografía: ')
    thumbnail = solicitar_texto('URL de la miniatura: ')
    post_photos(album_id, titulo, url, thumbnail)


def actualizar_photo():
    id_photo = solicitar_entero_rango('Ingrese ID de la fotografía [1-5000]: ', 1, 5000)
    album_id = solicitar_entero_rango('Ingrese ID del álbum [1-100]: ', 1, 100)
    titulo = solicitar_texto('Nuevo título de la fotografía: ')
    url = solicitar_texto('Nueva URL de la fotografía: ')
    thumbnail = solicitar_texto('Nueva URL de la miniatura: ')
    update_photo(id_photo, album_id, titulo, url, thumbnail)


def eliminar_photo():
    id_photo = solicitar_entero('Ingrese ID de la fotografía a eliminar: ')
    if id_photo <= 0:
        print('El ID debe ser mayor que 0.')
        return
    delete_photo(id_photo)