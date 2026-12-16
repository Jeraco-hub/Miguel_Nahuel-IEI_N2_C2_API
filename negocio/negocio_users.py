"""Operaciones de negocio para el recurso users de JSONPlaceholder."""

import requests
from prettytable import PrettyTable
from auxiliares.urls import users_url


def _respuesta_exitosa(respuesta):
    return 200 <= respuesta.status_code < 300


def get_users(tabla: PrettyTable):
    """Carga todos los usuarios en la tabla extrayendo campos anidados."""
    try:
        respuesta = requests.get(users_url, timeout=10)
        if _respuesta_exitosa(respuesta) and respuesta.content:
            tabla.field_names = [
                'Id', 'Nombre', 'Usuario', 'Email', 'Dirección (Ciudad)', 'Teléfono', 'Sitio Web', 'Empresa'
            ]
            tabla.max_width = {
                'Id': 5, 'Nombre': 20, 'Usuario': 15, 'Email': 25,
                'Dirección (Ciudad)': 25, 'Teléfono': 20, 'Sitio Web': 18, 'Empresa': 22
            }
            for u in respuesta.json():
                address = u.get('address', {})
                direccion_texto = f"{address.get('street', 'N/A')}, {address.get('city', 'N/A')}"
                company_name = u.get('company', {}).get('name', 'N/A')

                tabla.add_row([
                    u['id'],
                    u['name'],
                    u['username'],
                    u['email'],
                    direccion_texto,
                    u['phone'],
                    u['website'],
                    company_name
                ])
        elif _respuesta_exitosa(respuesta):
            print('La API no devolvió usuarios.')
        else:
            print(f'Error HTTP {respuesta.status_code}: No se pudieron obtener los usuarios.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')
    return tabla


def get_user_by_id(user_id: int):
    """Obtiene un usuario por su ID."""
    try:
        respuesta = requests.get(f'{users_url}/{user_id}', timeout=10)
        if _respuesta_exitosa(respuesta) and respuesta.content:
            return respuesta.json()
        print(f'Error HTTP {respuesta.status_code}: No se encontró el usuario {user_id}.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')
    return None


def post_users(name: str, username: str, email: str, address: dict, phone: str, website: str, company: dict):
    """Crea un nuevo usuario respetando los objetos anidados address y company."""
    payload = {
        'name': name,
        'username': username,
        'email': email,
        'address': address,
        'phone': phone,
        'website': website,
        'company': company
    }
    try:
        respuesta = requests.post(users_url, json=payload, timeout=10)
        if _respuesta_exitosa(respuesta):
            print(f'Usuario creado con éxito (HTTP {respuesta.status_code}):')
            if respuesta.content:
                print(respuesta.json())
        else:
            print(f'Error HTTP {respuesta.status_code}: No se pudo crear el usuario.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')


def update_user(user_id: int, name: str, username: str, email: str, address: dict, phone: str, website: str, company: dict):
    """Actualiza un usuario existente."""
    payload = {
        'id': user_id,
        'name': name,
        'username': username,
        'email': email,
        'address': address,
        'phone': phone,
        'website': website,
        'company': company
    }
    try:
        respuesta = requests.put(f'{users_url}/{user_id}', json=payload, timeout=10)
        if _respuesta_exitosa(respuesta):
            print(f'Usuario actualizado con éxito (HTTP {respuesta.status_code}):')
            if respuesta.content:
                print(respuesta.json())
        else:
            print(f'Error HTTP {respuesta.status_code}: No se pudo actualizar el usuario.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')


def delete_user(user_id: int):
    """Elimina un usuario por su ID."""
    try:
        respuesta = requests.delete(f'{users_url}/{user_id}', timeout=10)
        if _respuesta_exitosa(respuesta):
            print(f'Usuario {user_id} eliminado con éxito (HTTP {respuesta.status_code}).')
        else:
            print(f'Error HTTP {respuesta.status_code}: No se pudo eliminar el usuario.')
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')