SELECT equipo AS equipo,
    SUM(jugado) AS pj, SUM(ganado) AS pg, SUM(empatado) AS pe, SUM(perdido) AS pp,
    SUM(gf) AS gf, SUM(gc) AS gc, SUM(gf - gc) AS dg, SUM(pts) AS pts
FROM (
    SELECT local AS equipo,
        CASE WHEN goles_local IS NOT NULL AND goles_visitante IS NOT NULL THEN 1 ELSE 0 END AS jugado,
        CASE WHEN goles_local IS NOT NULL AND goles_local > goles_visitante THEN 1 ELSE 0 END AS ganado,
        CASE WHEN goles_local IS NOT NULL AND goles_local = goles_visitante THEN 1 ELSE 0 END AS empatado,
        CASE WHEN goles_local IS NOT NULL AND goles_local < goles_visitante THEN 1 ELSE 0 END AS perdido,
        COALESCE(goles_local, 0) AS gf, COALESCE(goles_visitante, 0) AS gc,
        CASE WHEN goles_local IS NULL OR goles_visitante IS NULL THEN 0 WHEN goles_local > goles_visitante THEN 3 WHEN goles_local = goles_visitante THEN 1 ELSE 0 END AS pts
    FROM partidos
    UNION ALL
    SELECT visitante AS equipo,
        CASE WHEN goles_local IS NOT NULL AND goles_visitante IS NOT NULL THEN 1 ELSE 0 END AS jugado,
        CASE WHEN goles_visitante IS NOT NULL AND goles_visitante > goles_local THEN 1 ELSE 0 END AS ganado,
        CASE WHEN goles_visitante IS NOT NULL AND goles_visitante = goles_local THEN 1 ELSE 0 END AS empatado,
        CASE WHEN goles_visitante IS NOT NULL AND goles_visitante < goles_local THEN 1 ELSE 0 END AS perdido,
        COALESCE(goles_visitante, 0) AS gf, COALESCE(goles_local, 0) AS gc,
        CASE WHEN goles_local IS NULL OR goles_visitante IS NULL THEN 0 WHEN goles_visitante > goles_local THEN 3 WHEN goles_visitante = goles_local THEN 1 ELSE 0 END AS pts
    FROM partidos
) AS resumen
GROUP BY equipo
ORDER BY pts DESC, dg DESC, gf DESC, equipo ASC;
