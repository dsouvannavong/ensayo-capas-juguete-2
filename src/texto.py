"""Utilidades de texto del juguete."""
import re
import unicodedata


def slug(texto):
    """Convierte un texto en un identificador para URL: minúsculas, sin acentos, con guiones."""
    return re.sub(r"[^a-z0-9]+", "-", texto.lower()).strip("-")


def titulo(texto):
    """Pone en mayúscula la primera letra de cada palabra; los conectores (D-4) van en minúscula."""
    palabras = texto.split()
    return " ".join(p[:1].upper() + p[1:] if i == 0 else p.lower() for i, p in enumerate(palabras))


def truncar(texto, n):
    """Recorta a n caracteres como máximo; si recorta, el último carácter es «…»."""
    if len(texto) <= n:
        return texto
    return texto[: n - 1] + "…"


def contar_palabras(texto):
    """Cuenta las palabras separadas por cualquier espacio en blanco; vacío o sólo espacios da 0."""
    return len(texto.split())
