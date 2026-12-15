# Revisión de la tarea: Tabla de posiciones

**Módulo:** datos
**Spec revisada:** `datos/specs/tabla-posiciones/spec.md`
**Estándares verificados:** `docs/estandares/general.md` y `docs/estandares/datos.md`

## Cumplimiento contra la Spec
- **HU-1:** Cumplida. El script `datos/liga.py` y la función `tabla_posiciones(base)` calculan y muestran la tabla de posiciones completa a partir de `data/partidos.csv`.
- **CA-1 (Puntaje y métricas):** Cumplido. Calcula `pj`, `pg`, `pe`, `pp`, `gf`, `gc`, `dg` y `pts` (3/1/0).
- **CA-2 (Ordenamiento):** Cumplido. Ordena por `pts DESC`, `dg DESC`, `gf DESC`, `equipo ASC`.
- **CA-3 (Partidos sin jugar en NULL):** Cumplido. Ignora los goles `NULL` en puntos y goles sin excluir al equipo de la tabla.

## Cumplimiento contra Estándares
- **`general.md`:** Funciones cortas (< 20 líneas), nombres de dominio en español sin tildes, tests con estructura Dado/Cuando/Entonces e IDs `CA-1`..`CA-3` y `HU-1`, sin modificaciones a los tests para forzarlos a pasar.
- **`datos.md`:** Consulta SQL separada en `sql/tabla_posiciones.sql` (24 líneas, palabras clave en MAYÚSCULA, columnas explícitas, alias con `AS`, tratamiento explícito de `NULL`), `tabla_posiciones` con type hints y docstring de una línea llamando únicamente a `consultar`.

## Resultado de pruebas
- Unitarios (`python -m pytest -m "not e2e"`): 4 passed.
- E2E (`python -m pytest -m e2e`): 2 passed.

## Comentarios para la clase
*(Escribí acá tu reflexión personal sobre qué te pareció trabajar con especificaciones antes de codificar o las dificultades con el entorno/agente).*
