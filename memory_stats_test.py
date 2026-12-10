from datetime import datetime

from memory_stats import *


def test_lee_partidas(ruta: str) -> None:
    print("TEST lee_partidas")
    partidas = lee_partidas(ruta)
    print("Número de partidas leídas:", len(partidas))
    print()
    print("Las dos primeras partidas son:")
    for partida in partidas[:2]:
        print(partida)
    print()
    print("Las dos últimas partidas son:")
    for partida in partidas[-2:]:
        print(partida)


def test_ranking(partidas: list[Partida], dificultad: Optional[str] = None, n: int = 3) -> None:
    print("TEST ranking")
    print(f"Las {n} mejores partidas de dificultad {dificultad} son:")
    for jugador, movimientos, segundos in ranking(partidas, dificultad, n):
        print(f"{jugador} con {movimientos} movimientos en {segundos} segundos.")


def test_jugador_con_mas_victorias(partidas: list[Partida]) -> None:
    print("TEST jugador_con_mas_victorias")
    jugador, victorias = jugador_con_mas_victorias(partidas)
    print(f"El jugador con más victorias es {jugador} con {victorias} partidas terminadas.")


def test_mejor_tiempo_por_tablero(partidas: list[Partida]) -> None:
    print("TEST mejor_tiempo_por_tablero")
    mejores = mejor_tiempo_por_tablero(partidas)
    for tablero in sorted(mejores):
        jugador, segundos = mejores[tablero]
        print(f"En el tablero {tablero.filas}x{tablero.columnas} el mejor tiempo es de "
              f"{jugador} con {segundos} segundos.")


def test_partidas_por_mes(partidas: list[Partida], jugador: Optional[str] = None) -> None:
    print("TEST partidas_por_mes")
    print(f"Las partidas por mes del jugador {jugador} son:")
    por_mes = partidas_por_mes(partidas, jugador)
    for mes in sorted(por_mes):
        print(f"{mes}: {por_mes[mes]}")


def partida_a_mano(id_partida: str, jugador: str, dia: int, movimientos: int,
                   segundos: int, parejas: int = 4) -> Partida:
    """Partida de 2x4 (4 parejas en total) hecha a mano para pruebas pequeñas."""
    return Partida(id_partida, jugador, datetime(2026, 11, dia, 10, 0), Tablero(2, 4),
                   movimientos, parejas, segundos, "FACIL")


def test_casos_extra(partidas: list[Partida]) -> None:
    """Casos de PRUEBAS.md que no salen en los datos de ejemplo."""
    print("TEST casos extra")

    # Listas y diccionarios vacíos
    assert ranking([]) == []
    assert partidas_por_mes([]) == {}
    assert mejor_tiempo_por_tablero([]) == {}
    assert jugador_con_mas_victorias([]) == (None, 0)

    # Empate de victorias: gana el primero por orden alfabético
    empate = [partida_a_mano("A1", "Zoe", 1, 5, 50),
              partida_a_mano("A2", "Ana", 2, 6, 60),
              partida_a_mano("A3", "Zoe", 3, 7, 70),
              partida_a_mano("A4", "Ana", 4, 8, 80)]
    assert jugador_con_mas_victorias(empate) == ("Ana", 2)

    # Empates en el ranking: movimientos, luego segundos, luego la más antigua
    ranking_empates = [partida_a_mano("B1", "Tres", 3, 5, 40),
                       partida_a_mano("B2", "Uno", 1, 5, 40),
                       partida_a_mano("B3", "Dos", 2, 5, 30),
                       partida_a_mano("B4", "Cuatro", 4, 4, 99)]
    assert ranking(ranking_empates, None, 4) == [
        ("Cuatro", 4, 99), ("Dos", 5, 30), ("Uno", 5, 40), ("Tres", 5, 40)]

    # Las partidas sin terminar no cuentan, aunque sean más rápidas
    sin_terminar = [partida_a_mano("C1", "Rapido", 1, 2, 5, parejas=1),
                    partida_a_mano("C2", "Lento", 2, 9, 90)]
    assert mejor_tiempo_por_tablero(sin_terminar) == {Tablero(2, 4): ("Lento", 90)}
    assert ranking(sin_terminar) == [("Lento", 9, 90)]

    # Empate a segundos en el mejor tiempo: la más antigua
    empate_tiempo = [partida_a_mano("D1", "Nueva", 9, 5, 30),
                     partida_a_mano("D2", "Antigua", 2, 6, 30)]
    assert mejor_tiempo_por_tablero(empate_tiempo) == {Tablero(2, 4): ("Antigua", 30)}

    # n mayor que las partidas disponibles
    assert len(ranking(partidas, "DIFICIL", 1000)) <= len(partidas)

    print("Todos los casos extra son correctos.")


if __name__ == "__main__":
    partidas = lee_partidas("./data/partidas.csv")

    test_lee_partidas("./data/partidas.csv")
    print()
    test_ranking(partidas)
    print()
    test_ranking(partidas, "DIFICIL")
    print()
    test_ranking(partidas, "FACIL", 5)
    print()
    test_jugador_con_mas_victorias(partidas)
    print()
    test_jugador_con_mas_victorias([])
    print()
    test_mejor_tiempo_por_tablero(partidas)
    print()
    test_partidas_por_mes(partidas)
    print()
    test_partidas_por_mes(partidas, "Bruno Salas")
    print()
    test_partidas_por_mes(partidas, "Nadie")
    print()
    test_casos_extra(partidas)
