# Tabla de posiciones

**Módulo:** datos
**Estado:** implementada

## Problema
El módulo `datos` carga los partidos de la Liga Correntina y consulta goles por fecha, pero no calcula la tabla de posiciones del torneo.

## Decisiones
- Puntaje: victoria = 3 puntos, empate = 1 punto, derrota = 0 puntos.
- Partidos sin jugar (`goles_local` o `goles_visitante` en `NULL`): no suman estadísticas, pero todos los equipos aparecen en la tabla (con 0 si no jugaron).
- Ordenamiento: puntos (DESC), diferencia de gol (DESC), goles a favor (DESC) y nombre del equipo (ASC).
- Columnas devueltas por fila: `(equipo, pj, pg, pe, pp, gf, gc, dg, pts)`.

## Historias de usuario

| ID | Como | Quiero | Para |
|---|---|---|---|
| HU-1 | Hincha o periodista de la liga | Consultar la tabla de posiciones actualizada a partir de los partidos cargados | Conocer el puesto, partidos jugados, goles y puntos de cada equipo |

## Criterios de aceptación

| ID | Historia | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-1 | HU-1 | Partidos jugados de local y visitante con victorias, empates y derrotas | Se ejecuta `tabla_posiciones(base)` | Calcula correctamente `pj`, `pg`, `pe`, `pp`, `gf`, `gc`, `dg` y `pts` (3/1/0) |
| CA-2 | HU-1 | Equipos empatados en puntos | Se ejecuta `tabla_posiciones(base)` | Ordena primero por `pts` DESC, luego `dg` DESC, `gf` DESC y `equipo` ASC |
| CA-3 | HU-1 | Partidos pendientes con goles en `NULL` | Se ejecuta `tabla_posiciones(base)` | Los partidos sin jugar no suman puntos ni goles, pero el equipo figura en la tabla |

## Fuera de alcance
- Filtrado por fecha específica o historial de posiciones fecha a fecha.
- Exportación a archivos externos o interfaz web.
