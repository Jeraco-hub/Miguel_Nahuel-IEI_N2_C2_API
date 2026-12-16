"""Operaciones de negocio para el recurso todos de JSONPlaceholder."""

import requests
from prettytable import PrettyTable
from auxiliares.urls import todos_url


def _respuesta_exitosa(respuesta):
    return 200 <= respuesta.status_code < 300


def get_todos(tabla: PrettyTable):
    """Carga todas las tareas en la tabla y la devuelve."""
    try:
        respuesta = requests.get(todos_url, timeout=10)
        if _respuesta_exitosa(respuesta) and respuesta.content:
            tabla.field_names = ['Id', 'Id Usuario', 'Título', 'Completado']
            tabla.max_width = {'Id': 8, 'Id Usuario': 10, 'Título': 50, 'Completado': 12}
            for todo in respuesta.json():
                estado = 'Sí' if todo['completed'] else 'No'
                tabla.add_row([todo['id'], todo['userId'], todo['title'], estado])
        elif _respuesta_exitosa(respuesta):
            print('La API no devolvió tareas.')
        else:
            print(f'Error HTTP {respuesta.status_code}: No se pudieron obtener las tareas.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')
    return tabla


def get_todo_by_id(todo_id: int):
    """Obtiene una tarea por su ID."""
    try:
        respuesta = requests.get(f'{todos_url}/{todo_id}', timeout=10)
        if _respuesta_exitosa(respuesta) and respuesta.content:
            return respuesta.json()
        print(f'Error HTTP {respuesta.status_code}: No se encontró la tarea {todo_id}.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')
    return None


def post_todos(user_id: int, title: str, completed: bool):
    """Crea una nueva tarea con valor booleano para completed."""
    payload = {'userId': user_id, 'title': title, 'completed': completed}
    try:
        respuesta = requests.post(todos_url, json=payload, timeout=10)
        if _respuesta_exitosa(respuesta):
            print(f'Tarea creada con éxito (HTTP {respuesta.status_code}):')
            if respuesta.content:
                print(respuesta.json())
        else:
            print(f'Error HTTP {respuesta.status_code}: No se pudo crear la tarea.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')


def update_todo(todo_id: int, user_id: int, title: str, completed: bool):
    """Actualiza una tarea existente."""
    payload = {'id': todo_id, 'userId': user_id, 'title': title, 'completed': completed}
    try:
        respuesta = requests.put(f'{todos_url}/{todo_id}', json=payload, timeout=10)
        if _respuesta_exitosa(respuesta):
            print(f'Tarea actualizada con éxito (HTTP {respuesta.status_code}):')
            if respuesta.content:
                print(respuesta.json())
        else:
            print(f'Error HTTP {respuesta.status_code}: No se pudo actualizar la tarea.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')


def delete_todo(todo_id: int):
    """Elimina una tarea por su ID."""
    try:
        respuesta = requests.delete(f'{todos_url}/{todo_id}', timeout=10)
        if _respuesta_exitosa(respuesta):
            print(f'Tarea {todo_id} eliminada con éxito (HTTP {respuesta.status_code}).')
        else:
            print(f'Error HTTP {respuesta.status_code}: No se pudo eliminar la tarea.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')