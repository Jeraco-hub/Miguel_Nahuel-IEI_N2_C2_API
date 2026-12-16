"""Menús para seleccionar grupos de datos y operaciones CRUD de JSONPlaceholder."""

from auxiliares import grupos
from presentacion.presentacion_posts import (
    obtener_posts, obtener_post_por_id, crear_post, actualizar_post, eliminar_post
)
from presentacion.presentacion_comments import (
    obtener_comments, obtener_comment_por_id, crear_comment, actualizar_comment, eliminar_comment
)
from presentacion.presentacion_albums import (
    obtener_albums, obtener_album_por_id, crear_album, actualizar_album, eliminar_album
)
from presentacion.presentacion_photos import (
    obtener_photos, obtener_photo_por_id, crear_photo, actualizar_photo, eliminar_photo
)
from presentacion.presentacion_todos import (
    obtener_todos, obtener_todo_por_id, crear_todo, actualizar_todo, eliminar_todo
)
from presentacion.presentacion_users import (
    obtener_users, obtener_user_por_id, crear_user, actualizar_user, eliminar_user
)


def _ejecutar_submenu(nombre_recurso: str, acciones: dict):
    """Muestra y gestiona el bucle de un submenú CRUD genérico."""
    while True:
        print(f"\n=== Operaciones de {nombre_recurso} ===")
        for opcion, (metodo, _) in acciones.items():
            print(f"{opcion}. {metodo}")
        print("6. Volver al menú principal")

        seleccion = input("Seleccione una operación [1-6]: ").strip()
        if seleccion == "6":
            return
        if seleccion in acciones:
            acciones[seleccion][1]()
        else:
            print("Opción no válida. Intente nuevamente.")


def menu_posts():
    acciones = {
        "1": ("GET (todas las publicaciones)", obtener_posts),
        "2": ("GET por ID", obtener_post_por_id),
        "3": ("POST (crear)", crear_post),
        "4": ("PUT (actualizar)", actualizar_post),
        "5": ("DELETE (eliminar)", eliminar_post),
    }
    _ejecutar_submenu("posts", acciones)


def menu_comments():
    acciones = {
        "1": ("GET (todos los comments)", obtener_comments),
        "2": ("GET por ID", obtener_comment_por_id),
        "3": ("POST (crear)", crear_comment),
        "4": ("PUT (actualizar)", actualizar_comment),
        "5": ("DELETE (eliminar)", eliminar_comment),
    }
    _ejecutar_submenu("comments", acciones)


def menu_albums():
    acciones = {
        "1": ("GET (todos los albums)", obtener_albums),
        "2": ("GET por ID", obtener_album_por_id),
        "3": ("POST (crear)", crear_album),
        "4": ("PUT (actualizar)", actualizar_album),
        "5": ("DELETE (eliminar)", eliminar_album),
    }
    _ejecutar_submenu("albums", acciones)


def menu_photos():
    acciones = {
        "1": ("GET (todas las photos)", obtener_photos),
        "2": ("GET por ID", obtener_photo_por_id),
        "3": ("POST (crear)", crear_photo),
        "4": ("PUT (actualizar)", actualizar_photo),
        "5": ("DELETE (eliminar)", eliminar_photo),
    }
    _ejecutar_submenu("photos", acciones)


def menu_todos():
    acciones = {
        "1": ("GET (todos los todos)", obtener_todos),
        "2": ("GET por ID", obtener_todo_por_id),
        "3": ("POST (crear)", crear_todo),
        "4": ("PUT (actualizar)", actualizar_todo),
        "5": ("DELETE (eliminar)", eliminar_todo),
    }
    _ejecutar_submenu("todos", acciones)


def menu_users():
    acciones = {
        "1": ("GET (todos los users)", obtener_users),
        "2": ("GET por ID", obtener_user_por_id),
        "3": ("POST (crear)", crear_user),
        "4": ("PUT (actualizar)", actualizar_user),
        "5": ("DELETE (eliminar)", eliminar_user),
    }
    _ejecutar_submenu("users", acciones)


def menu_principal():
    """Menú principal de navegación entre los 6 recursos."""
    submenus = {
        "posts": menu_posts,
        "comments": menu_comments,
        "albums": menu_albums,
        "photos": menu_photos,
        "todos": menu_todos,
        "users": menu_users,
    }

    while True:
        print("\n=== Menú principal JSONPlaceholder ===")
        for opcion, grupo in grupos.items():
            print(f"{opcion}. {grupo}")

        seleccion = input("Seleccione el grupo de datos [0-6]: ").strip()
        if seleccion == "0":
            print("Cerrando aplicación...")
            break
        if seleccion in grupos:
            grupo = grupos[seleccion]
            print(f"\nGrupo seleccionado: {grupo}")
            submenus[grupo]()
        else:
            print("Opción no válida. Intente nuevamente.")