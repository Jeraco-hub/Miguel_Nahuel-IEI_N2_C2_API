"""Interfaz de usuario para el recurso comments."""

from prettytable import PrettyTable, HRuleStyle
from auxiliares import solicitar_entero, solicitar_entero_rango, solicitar_texto
from negocio import get_comments, get_comment_by_id, post_comments, update_comment, delete_comment


def obtener_comments():
    print("Cargando los 500 comentarios desde la API...")
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla = get_comments(tabla)
    if len(tabla.rows) > 0:
        print(tabla)


def obtener_comment_por_id():
    id_comment = solicitar_entero_rango('Ingrese ID del comentario [1-500]: ', 1, 500)
    comment = get_comment_by_id(id_comment)
    if comment is None:
        return
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Id Post', 'Nombre', 'Correo', 'Comentario']
    tabla.max_width = {'Nombre': 25, 'Correo': 25, 'Comentario': 50}
    tabla.add_row([comment['id'], comment['postId'], comment['name'], comment['email'], comment['body']])
    print(tabla)


def crear_comment():
    post_id = solicitar_entero_rango('Ingrese ID de publicación asociada [1-100]: ', 1, 100)
    nombre = solicitar_texto('Nombre del comentario: ')
    correo = solicitar_texto('Correo electrónico: ')
    contenido = solicitar_texto('Contenido del comentario: ')
    post_comments(post_id, nombre, correo, contenido)


def actualizar_comment():
    id_comment = solicitar_entero_rango('Ingrese ID del comentario [1-500]: ', 1, 500)
    post_id = solicitar_entero_rango('Ingrese ID de publicación asociada [1-100]: ', 1, 100)
    nombre = solicitar_texto('Nuevo nombre del comentario: ')
    correo = solicitar_texto('Nuevo correo electrónico: ')
    contenido = solicitar_texto('Nuevo contenido del comentario: ')
    update_comment(id_comment, post_id, nombre, correo, contenido)


def eliminar_comment():
    id_comment = solicitar_entero('Ingrese ID del comentario a eliminar: ')
    if id_comment <= 0:
        print('El ID debe ser mayor que 0.')
        return
    delete_comment(id_comment)