"""Interfaz de usuario para el recurso todos."""

from prettytable import PrettyTable, HRuleStyle
from auxiliares import solicitar_entero, solicitar_entero_rango, solicitar_texto, solicitar_booleano
from negocio import get_todos, get_todo_by_id, post_todos, update_todo, delete_todo


def obtener_todos():
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla = get_todos(tabla)
    if len(tabla.rows) > 0:
        print(tabla)


def obtener_todo_por_id():
    id_todo = solicitar_entero_rango('Ingrese ID de la tarea [1-200]: ', 1, 200)
    todo = get_todo_by_id(id_todo)
    if todo is None:
        return
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Id Usuario', 'Título', 'Completado']
    estado = 'Sí' if todo['completed'] else 'No'
    tabla.add_row([todo['id'], todo['userId'], todo['title'], estado])
    print(tabla)


def crear_todo():
    user_id = solicitar_entero_rango('Ingrese ID de usuario [1-10]: ', 1, 10)
    titulo = solicitar_texto('Título de la tarea: ')
    completado = solicitar_booleano('¿La tarea está completada?')
    post_todos(user_id, titulo, completado)


def actualizar_todo():
    id_todo = solicitar_entero_rango('Ingrese ID de la tarea [1-200]: ', 1, 200)
    user_id = solicitar_entero_rango('Ingrese ID de usuario [1-10]: ', 1, 10)
    titulo = solicitar_texto('Nuevo título de la tarea: ')
    completado = solicitar_booleano('¿La tarea está completada?')
    update_todo(id_todo, user_id, titulo, completado)


def eliminar_todo():
    id_todo = solicitar_entero('Ingrese ID de la tarea a eliminar: ')
    if id_todo <= 0:
        print('El ID debe ser mayor que 0.')
        return
    delete_todo(id_todo)