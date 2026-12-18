"""Validaciones de datos ingresados por el usuario y de los datos a enviar."""

import re


def texto_obligatorio(valor, campo, maximo=500):
    valor = str(valor).strip()
    if not valor:
        raise ValueError(f'El campo {campo} es obligatorio.')
    if len(valor) > maximo:
        raise ValueError(f'El campo {campo} admite hasta {maximo} caracteres.')
    return valor


def entero(valor, campo):
    try:
        return int(str(valor).strip())
    except (TypeError, ValueError):
        raise ValueError(f'{campo} debe ser un número entero.') from None


def entero_positivo(valor, campo):
    numero = entero(valor, campo)
    if numero <= 0:
        raise ValueError(f'{campo} debe ser mayor que cero.')
    return numero


def entero_en_rango(valor, campo, minimo, maximo):
    numero = entero(valor, campo)
    if not minimo <= numero <= maximo:
        raise ValueError(f'{campo} debe estar entre {minimo} y {maximo}.')
    return numero


def booleano(valor, campo):
    if isinstance(valor, bool):
        return valor
    texto = str(valor).strip().lower()
    if texto in ('true', '1', 'sí', 'si', 'y', 'yes'):
        return True
    if texto in ('false', '0', 'no'):
        return False
    raise ValueError(f'{campo} debe ser true o false.')


def correo(valor, campo='email'):
    correo_texto = texto_obligatorio(valor, campo, maximo=150).lower()
    if not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+', correo_texto):
        raise ValueError(f'{campo} no tiene un formato de correo válido.')
    return correo_texto


def objeto(valor, campo):
    if not isinstance(valor, dict) or not valor:
        raise ValueError(f'{campo} debe ser un objeto con sus campos.')
    return valor


def campos_obligatorios(datos, campos):
    """Verifica que el diccionario contenga todos los campos requeridos."""
    if not isinstance(datos, dict):
        raise ValueError('Los datos deben enviarse como un diccionario.')
    faltantes = [campo for campo in campos if str(datos.get(campo, '')).strip() == '']
    if faltantes:
        raise ValueError(f'Faltan campos obligatorios: {", ".join(faltantes)}.')
    return datos
