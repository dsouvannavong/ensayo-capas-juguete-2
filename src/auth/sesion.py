"""Caducidad de sesiones del juguete.

Los instantes son segundos desde epoch y siempre llegan como argumento: nada aquí lee el reloj.
"""

DURACION_SESION_S = 30 * 60


def expira_en(emitida_en):
    """Instante en que caduca una sesión emitida en `emitida_en`."""
    return emitida_en + DURACION_SESION_S


def es_valida(emitida_en, ahora):
    """True si la sesión emitida en `emitida_en` sigue vigente en `ahora`."""
    return ahora < expira_en(emitida_en)


def segundos_restantes(emitida_en, ahora):
    """Segundos que le quedan en `ahora` a la sesión emitida en `emitida_en`; nunca negativo."""
    return max(0, expira_en(emitida_en) - ahora)
