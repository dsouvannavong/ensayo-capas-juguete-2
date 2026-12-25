"""Utilidades de texto del juguete."""
import re
import unicodedata


def slug(texto):
    """Convierte un texto en un identificador para URL: minúsculas, sin acentos, con guiones."""
    sin_acentos = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode("ascii")
    return sin_acentos.strip().lower().replace(" ", "-")


def titulo(texto):
    """Pone en mayúscula la primera letra de cada palabra."""
    return " ".join(p[:1].upper() + p[1:] for p in texto.split())


def truncar(texto, n):
    """Recorta a n caracteres como máximo; si recorta, el último carácter es «…»."""
    if len(texto) <= n:
        return texto
    return texto[: n - 1] + "…"


def contar_palabras(texto):
    """Cuenta las palabras separadas por cualquier espacio en blanco; vacío o sólo espacios da 0."""
    return len(texto.split())
