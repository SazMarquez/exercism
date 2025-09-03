"""Funciones utilizadas para preparar la deliciosa lasaña de Guido.

Aprende sobre Guido, el creador del lenguaje Python:
https://en.wikipedia.org/wiki/Guido_van_Rossum

Esta es una cadena de documentación de módulo, utilizada para describir la
funcionalidad de un módulo y sus funciones y/o clases.
"""

# Constantes para el tiempo de horneado y preparación
EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 2

def bake_time_remaining(elapsed_bake_time):
    """Calcula el tiempo de horneado restante.

    :param elapsed_bake_time: int - tiempo de horneado ya transcurrido.
    :return: int - tiempo de horneado restante (en minutos) derivado de 'EXPECTED_BAKE_TIME'.

    Esta función toma los minutos reales que la lasaña ha estado en el horno como
    argumento y devuelve cuántos minutos todavía necesita hornearse
    basado en el `EXPECTED_BAKE_TIME`.
    """
    return EXPECTED_BAKE_TIME - elapsed_bake_time

def preparation_time_in_minutes(number_of_layers):
    """Calcula el tiempo total de preparación.

    :param number_of_layers: int - el número de capas de la lasaña.
    :return: int - tiempo total de preparación (en minutos).

    Esta función toma el número de capas en la lasaña como argumento y devuelve
    cuántos minutos tardó en prepararse.
    """
    return number_of_layers * PREPARATION_TIME

def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calcula el tiempo total transcurrido.

    :param number_of_layers: int - el número de capas de la lasaña.
    :param elapsed_bake_time: int - tiempo de horneado ya transcurrido.
    :return: int - tiempo total transcurrido (en minutos).

    Esta función toma el número de capas y el tiempo de horneado transcurrido
    como argumentos y devuelve el tiempo total transcurrido.
    """
    preparation_time = preparation_time_in_minutes(number_of_layers)
    return preparation_time + elapsed_bake_time