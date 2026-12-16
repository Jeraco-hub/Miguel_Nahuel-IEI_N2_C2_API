# Proyecto: Consumo de API JSONPlaceholder

Este proyecto es una aplicación de consola hecha en Python para practicar el consumo de una API REST pública (**JSONPlaceholder**) y aplicar la estructura modular por capas vista en clases.

---

## ¿Qué hace el programa?

Permite navegar por un menú en consola y realizar operaciones CRUD (consultar, crear, actualizar y eliminar datos) sobre los 6 recursos de la API:

1. **posts** (publicaciones)
2. **comments** (comentarios)
3. **albums** (álbumes)
4. **photos** (fotografías)
5. **todos** (tareas con estado completado `True`/`False`)
6. **users** (usuarios con datos anidados de dirección y empresa)

> **Nota:** Como JSONPlaceholder es una API de prueba, las operaciones `POST`, `PUT` y `DELETE` devuelven una respuesta de éxito de ejemplo (código HTTP 200 o 201), pero los cambios no se guardan de forma permanente en el servidor.

---

## Estructura del proyecto

El código está ordenado en carpetas según su responsabilidad:

- `main.py`: Archivo principal que inicia el programa.
- `auxiliares/`: Contiene las URLs de la API, las opciones del menú y las funciones para validar que no se ingresen datos vacíos o letras donde van números.
- `negocio/`: Se encarga de hacer las peticiones HTTP (`GET`, `POST`, `PUT`, `DELETE`) usando la librería `requests` y armar las tablas con `prettytable`.
- `presentación/`: Muestra los menús, pide los datos por consola e imprime los resultados al usuario.

---

## Requisitos e instalación

Para ejecutar el proyecto se necesita tener instalado Python 3 y las librerías `requests` y `prettytable`.

1. Instalar las dependencias desde la terminal:
   ```bash
   python -m pip install -r requirements.txt

2. Ejecutar la aplicación desde la carpeta raíz:
   ```bash
   python main.py