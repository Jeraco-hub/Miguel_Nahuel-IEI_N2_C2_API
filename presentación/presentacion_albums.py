"""Interfaz de usuario para el recurso albums."""

from prettytable import PrettyTable, HRuleStyle
from auxiliares import solicitar_entero, solicitar_entero_rango, solicitar_texto
from negocio import get_albums, get_album_by_id, post_albums, update_album, delete_album


def obtener_albums():
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla = get_albums(tabla)
    if len(tabla.rows) > 0:
        print(tabla)


def obtener_album_por_id():
    id_album = solicitar_entero_rango('Ingrese ID del álbum [1-100]: ', 1, 100)
    album = get_album_by_id(id_album)
    if album is None:
        return
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Id Usuario', 'Título']
    tabla.add_row([album['id'], album['userId'], album['title']])
    print(tabla)


def crear_album():
    user_id = solicitar_entero_rango('Ingrese ID de usuario [1-10]: ', 1, 10)
    titulo = solicitar_texto('Título del álbum: ')
    post_albums(user_id, titulo)


def actualizar_album():
    id_album = solicitar_entero_rango('Ingrese ID del álbum [1-100]: ', 1, 100)
    user_id = solicitar_entero_rango('Ingrese ID de usuario [1-10]: ', 1, 10)
    titulo = solicitar_texto('Nuevo título del álbum: ')
    update_album(id_album, user_id, titulo)


def eliminar_album():
    id_album = solicitar_entero('Ingrese ID del álbum a eliminar: ')
    if id_album <= 0:
        print('El ID debe ser mayor que 0.')
        return
    delete_album(id_album)