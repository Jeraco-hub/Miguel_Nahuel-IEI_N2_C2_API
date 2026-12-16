"""Interfaz de usuario para el recurso posts."""

from prettytable import PrettyTable, HRuleStyle
from auxiliares import solicitar_entero, solicitar_entero_rango, solicitar_texto
from negocio import get_posts, get_post_by_id, post_posts, update_post, delete_post


def obtener_posts():
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla = get_posts(tabla)
    if len(tabla.rows) > 0:
        print(tabla)


def obtener_post_por_id():
    id_post = solicitar_entero_rango('Ingrese ID de la publicación [1-100]: ', 1, 100)
    post = get_post_by_id(id_post)
    if post is None:
        return
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Id Usuario', 'Título', 'Contenido']
    tabla.max_width = {'Título': 35, 'Contenido': 60}
    tabla.add_row([post['id'], post['userId'], post['title'], post['body']])
    print(tabla)


def crear_post():
    id_usuario = solicitar_entero_rango('Ingrese ID de usuario [1-10]: ', 1, 10)
    titulo = solicitar_texto('Título de la publicación: ')
    contenido = solicitar_texto('Contenido de la publicación: ')
    post_posts(id_usuario, titulo, contenido)


def actualizar_post():
    id_post = solicitar_entero_rango('Ingrese ID de la publicación [1-100]: ', 1, 100)
    id_usuario = solicitar_entero_rango('Ingrese ID de usuario [1-10]: ', 1, 10)
    titulo = solicitar_texto('Nuevo título de la publicación: ')
    contenido = solicitar_texto('Nuevo contenido de la publicación: ')
    update_post(id_post, id_usuario, titulo, contenido)


def eliminar_post():
    id_post = solicitar_entero('Ingrese ID de la publicación a eliminar: ')
    if id_post <= 0:
        print('El ID debe ser mayor que 0.')
        return
    delete_post(id_post)