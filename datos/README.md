# Datos: tabla de posiciones

**Pedido:** "Quiero la tabla de posiciones del torneo."

- Datos: `data/partidos.csv` (los goles vacíos son partidos sin jugar).
- Dónde: una consulta nueva `sql/posiciones.sql` y su función en `liga.py`.
- Ejemplo a seguir: `sql/goles_por_fecha.sql` y `tests/test_liga.py`.
- E2E: en `tests/`, marcado con `@pytest.mark.e2e`.

El pedido está incompleto a propósito: descubrí qué falta decidir.

Probar a mano: `python liga.py`


## Implementación: Tabla de posiciones

- Consulta SQL en `sql/tabla_posiciones.sql` y función `tabla_posiciones(base)` en `liga.py`.
- Devuelve `(equipo, pj, pg, pe, pp, gf, gc, dg, pts)` ordenados por `pts DESC, dg DESC, gf DESC, equipo ASC`.
- Ejecutar `python liga.py` para ver la tabla de posiciones por consola.
