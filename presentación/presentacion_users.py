"""Interfaz de usuario para el recurso users."""

from prettytable import PrettyTable, HRuleStyle
from auxiliares import solicitar_entero, solicitar_entero_rango, solicitar_texto
from negocio import get_users, get_user_by_id, post_users, update_user, delete_user


def obtener_users():
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla = get_users(tabla)
    if len(tabla.rows) > 0:
        print(tabla)


def obtener_user_por_id():
    id_user = solicitar_entero_rango('Ingrese ID del usuario [1-10]: ', 1, 10)
    u = get_user_by_id(id_user)
    if u is None:
        return

    address = u.get('address', {})
    company = u.get('company', {})
    direccion_completa = f"{address.get('street', '')} {address.get('suite', '')}, {address.get('city', '')} ({address.get('zipcode', '')})"
    empresa_completa = f"{company.get('name', '')} - {company.get('catchPhrase', '')}"

    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Nombre', 'Usuario', 'Email', 'Dirección', 'Teléfono', 'Web', 'Empresa']
    tabla.max_width = {'Dirección': 30, 'Empresa': 30}
    tabla.add_row([
        u['id'], u['name'], u['username'], u['email'],
        direccion_completa, u['phone'], u['website'], empresa_completa
    ])
    print(tabla)


def _solicitar_datos_usuario():
    """Solicita todos los datos del usuario, incluyendo objetos anidados."""
    nombre = solicitar_texto('Nombre completo: ')
    username = solicitar_texto('Nombre de usuario (username): ')
    email = solicitar_texto('Correo electrónico: ')
    telefono = solicitar_texto('Teléfono: ')
    website = solicitar_texto('Sitio web: ')

    print('--- Datos de Dirección (address) ---')
    calle = solicitar_texto('Calle: ')
    depto = solicitar_texto('Suite/Depto: ')
    ciudad = solicitar_texto('Ciudad: ')
    codigo_postal = solicitar_texto('Código postal: ')
    address = {'street': calle, 'suite': depto, 'city': ciudad, 'zipcode': codigo_postal}

    print('--- Datos de Empresa (company) ---')
    nombre_emp = solicitar_texto('Nombre de la empresa: ')
    eslogan = solicitar_texto('Eslogan (catchPhrase): ')
    rubro = solicitar_texto('Área/Rubro (bs): ')
    company = {'name': nombre_emp, 'catchPhrase': eslogan, 'bs': rubro}

    return nombre, username, email, address, telefono, website, company


def crear_user():
    datos = _solicitar_datos_usuario()
    post_users(*datos)


def actualizar_user():
    id_user = solicitar_entero_rango('Ingrese ID del usuario [1-10]: ', 1, 10)
    datos = _solicitar_datos_usuario()
    update_user(id_user, *datos)


def eliminar_user():
    id_user = solicitar_entero('Ingrese ID del usuario a eliminar: ')
    if id_user <= 0:
        print('El ID debe ser mayor que 0.')
        return
    delete_user(id_user)