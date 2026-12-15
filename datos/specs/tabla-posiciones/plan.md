# Plan: Tabla de posiciones

**Módulo:** datos
**Spec:** `spec.md`

## Archivo de código
Ruta del único archivo de código que se toca (según el estándar del módulo):

- `datos/liga.py` (acompañado por la consulta `datos/sql/tabla_posiciones.sql`)

## Enfoque
3 a 5 líneas: cómo se resuelve, sin código.

- Crear la consulta `datos/sql/tabla_posiciones.sql` que unifica mediante `UNION ALL` los partidos como local y visitante de cada equipo.
- Tratar explícitamente los goles en `NULL` para que los partidos pendientes no sumen puntos, goles ni jugados, manteniendo al equipo en el listado.
- Agrupar por equipo, calcular `pj`, `pg`, `pe`, `pp`, `gf`, `gc`, `dg` y `pts`, y ordenar por `pts DESC, dg DESC, gf DESC, equipo ASC`.
- Exponer `tabla_posiciones(base)` en `datos/liga.py` invocando únicamente `consultar(base, "tabla_posiciones")`.

## Estándares que aplican
Solo los que importan para esta tarea (nombres, límites, arquitectura).

- SQL en `sql/tabla_posiciones.sql` con palabras clave en MAYÚSCULA, una cláusula por línea, columnas explícitas, alias con `AS`, tratamiento explícito de `NULL` y máximo 25 líneas (o el límite definido en `datos.md`).
- Función `tabla_posiciones(base)` en `datos/liga.py` con type hints y docstring de una línea en español.
- Tests unitarios nombrados `test_ca1_<frase>`, `test_ca2_<frase>`, `test_ca3_<frase>` en `datos/tests/test_liga.py` y E2E en `datos/tests/test_e2e.py` con `@pytest.mark.e2e`.

## Riesgos y casos borde
- Equipos que solo tienen partidos con goles en `NULL`: deben aparecer igualmente con 0 en todas sus estadísticas.
- Diferencia de gol negativa en equipos sin victorias.
