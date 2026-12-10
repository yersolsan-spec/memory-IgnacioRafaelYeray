# Comprobaciones visibles de M3

## Parte 1 · El juego

Prueba las funciones de lógica antes de abrir la interfaz gráfica (el bloque final de
`logic_student.py` es un buen punto de partida):

- `descubre_carta` devuelve `False` para una posición fuera del tablero, para una carta
  ya visible o encontrada y cuando ya hay dos cartas pendientes;
- nunca hay más de dos cartas en `"pendientes"`;
- `resuelve_turno` deja una pareja en `ENCONTRADA` y vuelve a ocultar dos símbolos
  distintos; en ambos casos suma un movimiento y vacía `"pendientes"`;
- `resuelve_turno` lanza `ValueError` si no hay exactamente dos cartas pendientes.

Después juega partidas de 2×4, 2×6 y 4×4 para comprobar la integración con el motor.

## Parte 2 · Las estadísticas

Escribe en `memory_stats_test.py` una función de prueba por ejercicio y comprueba que
`python memory_stats_test.py` imprime los «Resultados esperados» del README. Además:

- `ranking(partidas, "FACIL", 5)` ordena bien los empates: a igualdad de movimientos, menos
  segundos; a igualdad de segundos, la partida más antigua;
- `ranking([])` y `partidas_por_mes([])` devuelven una lista y un diccionario vacíos;
- `jugador_con_mas_victorias` resuelve un empate por orden alfabético: los datos de ejemplo
  no traen ninguno, así que pruébalo con una lista pequeña de `Partida` hecha a mano;
- en `mejor_tiempo_por_tablero`, la partida más rápida del tablero 6×6 no está terminada y
  no debe salir;
- al completar una partida en el juego, la tuya aparece en `data/mis_partidas.csv` y, si
  es de las mejores de su dificultad, en la clasificación.

---

# Registro de pruebas realizadas

## Parte 1 · El juego (`python logic_student.py` y pruebas con casos de borde)

| Prueba | Resultado |
|---|---|
| `descubre_carta` con posición fuera del tablero (`-1`, fila y columna superiores al tamaño) | `False`, no cambia nada |
| `descubre_carta` sobre una carta ya visible | `False` |
| `descubre_carta` sobre una carta ya encontrada | `False` |
| `descubre_carta` con dos cartas ya pendientes | `False`; `"pendientes"` nunca pasa de 2 |
| `resuelve_turno` con dos símbolos iguales | `True`; ambas `ENCONTRADA`, `parejas` +1, `movimientos` +1, `pendientes` vacía |
| `resuelve_turno` con dos símbolos distintos | `False`; ambas vuelven a `OCULTA`, `movimientos` +1, `pendientes` vacía |
| `resuelve_turno` con 0 o 1 cartas pendientes | lanza `ValueError` |
| Integración con el motor: partida jugada y completada | funciona y se crea `data/mis_partidas.csv` |
| Al completar una partida, se pinta la clasificación de su dificultad | aparece en pantalla |

## Parte 2 · Las estadísticas (`python memory_stats_test.py`)

| Prueba | Resultado |
|---|---|
| `lee_partidas` | 73 partidas; primeras y últimas iguales a las del README |
| `ranking(partidas)`, `ranking(partidas, "DIFICIL")`, `ranking(partidas, "FACIL", 5)` | igual que los resultados esperados, incluidos los desempates |
| Empates del ranking con una lista hecha a mano (movimientos, segundos, antigüedad) | orden correcto |
| `ranking([])` | devuelve `[]` |
| `jugador_con_mas_victorias(partidas)` | Aitana Rey con 11 |
| `jugador_con_mas_victorias([])` | `(None, 0)` |
| Empate de victorias con lista hecha a mano | gana el primero por orden alfabético |
| `mejor_tiempo_por_tablero(partidas)` | igual que el README; el 6x6 sale con Aitana Rey, 151 s (la partida más rápida no estaba terminada) |
| Empate a segundos en el mejor tiempo | gana la partida más antigua |
| `partidas_por_mes(partidas)`, con `"Bruno Salas"` y con `"Nadie"` | igual que el README (el último, vacío) |
| `partidas_por_mes([])` | devuelve `{}` |
