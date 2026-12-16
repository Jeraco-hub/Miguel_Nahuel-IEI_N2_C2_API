"""Funciones auxiliares de validación de entradas por consola."""


def solicitar_entero(mensaje: str) -> int:
    """Solicita un número entero y repite hasta obtener uno válido."""
    while True:
        valor = input(mensaje).strip()
        if valor == "":
            print("La entrada no puede estar vacía.")
            continue
        try:
            return int(valor)
        except ValueError:
            print("Ingrese un número entero válido.")


def solicitar_entero_rango(mensaje: str, minimo: int, maximo: int) -> int:
    """Solicita un entero validando que esté dentro del rango permitido."""
    while True:
        numero = solicitar_entero(mensaje)
        if minimo <= numero <= maximo:
            return numero
        print(f"El valor debe estar entre {minimo} y {maximo}.")


def solicitar_texto(mensaje: str) -> str:
    """Solicita un texto obligando a que no quede vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto != "":
            return texto
        print("Este campo es obligatorio. Intente nuevamente.")


def solicitar_booleano(mensaje: str) -> bool:
    """Solicita una confirmación s/n y la convierte en booleano True/False."""
    while True:
        respuesta = input(f"{mensaje} [s/n]: ").strip().lower()
        if respuesta in ("s", "si", "sí", "true", "1"):
            return True
        if respuesta in ("n", "no", "false", "0"):
            return False
        print("Opción no válida. Ingrese 's' para Sí o 'n' para No.")