"""Funciones de presentación compartidas por todos los recursos."""

from prettytable import PrettyTable

from auxiliares import validaciones

LARGO_MAXIMO = 50


def ejecutar(accion):
    """Ejecuta una acción de presentación y muestra sus errores de forma amigable."""
    try:
        accion()
    except ValueError as error:
        print(f'\nNo se pudo realizar la operación: {error}')


def pedir_id(mensaje='ID: '):
    """Pide un ID al usuario.

    El rango válido de cada recurso se valida en la capa de negocio
    (posts 1-100, comments 1-500, photos 1-5000, todos 1-200, users 1-10).
    """
    return validaciones.entero_positivo(input(mensaje).strip(), 'ID')


def pedir_texto(campo, actual=None):
    if actual is None:
        return validaciones.texto_obligatorio(input(f'{campo}: ').strip(), campo)
    valor = input(f'{campo} [{formatear(actual)}] (Enter para conservar): ').strip()
    return actual if not valor else validaciones.texto_obligatorio(valor, campo)


def pedir_entero(campo, actual=None):
    if actual is None:
        return validaciones.entero_positivo(input(f'{campo}: ').strip(), campo)
    valor = input(f'{campo} [{actual}] (Enter para conservar): ').strip()
    return actual if not valor else validaciones.entero_positivo(valor, campo)


def pedir_correo(campo, actual=None):
    if actual is None:
        return validaciones.correo(input(f'{campo}: ').strip(), campo)
    valor = input(f'{campo} [{formatear(actual)}] (Enter para conservar): ').strip()
    return actual if not valor else validaciones.correo(valor, campo)


def pedir_booleano(campo, actual=None):
    if actual is None:
        return validaciones.booleano(
            input(f'{campo} (true/false): ').strip(), campo
        )
    valor = input(
        f'{campo} [{formatear(actual)}] (Enter para conservar): '
    ).strip()
    return actual if not valor else validaciones.booleano(valor, campo)


def formatear(valor):
    """Convierte un valor de la API en texto apto para tablas y mensajes."""
    if isinstance(valor, bool):
        return 'true' if valor else 'false'
    if isinstance(valor, dict):
        return '; '.join(f'{clave}: {formatear(item)}' for clave, item in valor.items())
    if isinstance(valor, list):
        return ', '.join(formatear(item) for item in valor)
    texto = str(valor)
    if len(texto) > LARGO_MAXIMO:
        return texto[:LARGO_MAXIMO - 3] + '...'
    return texto


def mostrar_objeto(objeto):
    """Muestra campo por campo un objeto devuelto por la API."""
    if not isinstance(objeto, dict) or not objeto:
        print('La API no devolvió datos para mostrar.')
        return
    for clave, valor in objeto.items():
        print(f'  {clave}: {formatear(valor)}')


def mostrar_listado(objetos, columnas):
    """Muestra una tabla con las columnas indicadas."""
    if not isinstance(objetos, list) or not objetos:
        print('No hay registros para mostrar.')
        return
    tabla = PrettyTable()
    tabla.field_names = columnas
    tabla.align = 'l'
    tabla.max_width = 40
    for objeto in objetos:
        if isinstance(objeto, dict):
            tabla.add_row([formatear(objeto.get(columna, '')) for columna in columnas])
        else:
            tabla.add_row([formatear(objeto)] + [''] * (len(columnas) - 1))
    print(tabla)
    print(f'Total: {len(objetos)} registro(s).')
