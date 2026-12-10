"""Hito M3 — Memory. Estadísticas de las partidas.

Completa las cinco funciones. Este módulo tiene el mismo formato que el examen práctico y
que el Control 2 (que usa datos muy parecidos a éstos, pero no idénticos): un CSV, dos
NamedTuple obligatorias y funciones que leen, filtran, agregan y ordenan esos datos.
NO cambies los nombres de las funciones, sus parámetros ni
los campos de las NamedTuple: el motor usa `lee_partidas` y `ranking` para pintar la
clasificación al terminar una partida.

Puedes añadir todas las funciones auxiliares que quieras. Escribe sus pruebas en
memory_stats_test.py y ejecuta ese módulo para probarlas.
"""

import csv
from datetime import datetime
from typing import NamedTuple, Optional

Tablero = NamedTuple("Tablero", [
    ("filas", int),
    ("columnas", int),
])

Partida = NamedTuple("Partida", [
    ("id_partida", str),
    ("jugador", str),
    ("fecha", datetime),
    ("tablero", Tablero),
    ("movimientos", int),
    ("parejas", int),
    ("segundos", int),
    ("dificultad", str),
])


def esta_terminada(partida: Partida) -> bool:
    """True si la partida ha encontrado todas las parejas de su tablero."""
    total_parejas = partida.tablero.filas * partida.tablero.columnas // 2
    return partida.parejas == total_parejas


def lee_partidas(ruta: str) -> list[Partida]:
    """Ejercicio 1: lee el CSV y devuelve la lista de partidas, en el orden del fichero."""
    partidas = []
    with open(ruta, encoding="utf-8", newline="") as fichero:
        lector = csv.reader(fichero)
        next(lector)  # saltamos la cabecera
        for fila in lector:
            if len(fila) == 0:
                continue
            tablero = Tablero(int(fila[3]), int(fila[4]))
            fecha = datetime.strptime(fila[2], "%Y-%m-%d %H:%M")
            partidas.append(Partida(fila[0], fila[1], fecha, tablero,
                                    int(fila[5]), int(fila[6]), int(fila[7]), fila[8]))
    return partidas


def ranking(partidas: list[Partida], dificultad: Optional[str] = None,
            n: int = 3) -> list[tuple[str, int, int]]:
    """Ejercicio 2: las n mejores partidas terminadas como (jugador, movimientos, segundos).

    Orden: menos movimientos, luego menos segundos y luego la más antigua.
    """
    candidatas = []
    for partida in partidas:
        if not esta_terminada(partida):
            continue
        if dificultad is not None and partida.dificultad != dificultad:
            continue
        candidatas.append(partida)

    ordenadas = sorted(candidatas,
                       key=lambda p: (p.movimientos, p.segundos, p.fecha))

    resultado = []
    for partida in ordenadas[:n]:
        resultado.append((partida.jugador, partida.movimientos, partida.segundos))
    return resultado


def jugador_con_mas_victorias(partidas: list[Partida]) -> tuple[Optional[str], int]:
    """Ejercicio 3: (jugador, victorias) del que más partidas ha terminado.

    En caso de empate gana el primero por orden alfabético. Sin victorias: (None, 0).
    """
    victorias = {}
    for partida in partidas:
        if esta_terminada(partida):
            victorias[partida.jugador] = victorias.get(partida.jugador, 0) + 1

    if len(victorias) == 0:
        return (None, 0)

    # Más victorias primero; a igualdad, orden alfabético
    mejor = sorted(victorias.items(), key=lambda par: (-par[1], par[0]))[0]
    return mejor


def mejor_tiempo_por_tablero(partidas: list[Partida]) -> dict[Tablero, tuple[str, int]]:
    """Ejercicio 4: por tablero, (jugador, segundos) de la partida terminada más rápida.

    Si hay empate a segundos, se queda la más antigua.
    """
    mejores = {}  # tablero -> la mejor Partida encontrada hasta ahora
    for partida in partidas:
        if not esta_terminada(partida):
            continue
        actual = mejores.get(partida.tablero)
        if actual is None:
            mejores[partida.tablero] = partida
        elif (partida.segundos, partida.fecha) < (actual.segundos, actual.fecha):
            mejores[partida.tablero] = partida

    resultado = {}
    for tablero, partida in mejores.items():
        resultado[tablero] = (partida.jugador, partida.segundos)
    return resultado


def partidas_por_mes(partidas: list[Partida],
                     jugador: Optional[str] = None) -> dict[str, int]:
    """Ejercicio 5: número de partidas jugadas cada mes ('YYYY-MM'), terminadas o no."""
    por_mes = {}
    for partida in partidas:
        if jugador is not None and partida.jugador != jugador:
            continue
        mes = partida.fecha.strftime("%Y-%m")
        por_mes[mes] = por_mes.get(mes, 0) + 1
    return por_mes
