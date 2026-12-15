import sqlite3
from liga import cargar, goles_por_fecha, tabla_posiciones


def _base_con_partidos(filas: list[tuple]) -> sqlite3.Connection:
    base = sqlite3.connect(":memory:")
    base.execute(
        "CREATE TABLE partidos (fecha INTEGER, local TEXT, visitante TEXT,"
        " goles_local INTEGER, goles_visitante INTEGER)"
    )
    base.executemany("INSERT INTO partidos VALUES (?, ?, ?, ?, ?)", filas)
    return base


def test_suma_los_goles_de_los_partidos_jugados():
    assert goles_por_fecha(cargar()) == [(1, 10), (2, 8)]


def test_ca1_calcula_metricas_y_puntaje_de_partidos_jugados():
    # Dado
    base = _base_con_partidos([
        (1, "Alvear", "Curupay", 2, 1),
        (2, "Curupay", "Alvear", 1, 1),
    ])
    # Cuando
    resultado = tabla_posiciones(base)
    # Entonces
    assert resultado == [
        ("Alvear", 2, 1, 1, 0, 3, 2, 1, 4),
        ("Curupay", 2, 0, 1, 1, 2, 3, -1, 1),
    ]


def test_ca2_ordena_por_puntos_diferencia_goles_favor_y_nombre():
    # Dado
    base = _base_con_partidos([
        (1, "Sportivo", "Mandiyu", 3, 0),
        (1, "Alvear", "Curupay", 2, 0),
        (2, "Boca Unidos", "Camba Cua", 2, 0),
    ])
    # Cuando
    resultado = tabla_posiciones(base)
    # Entonces
    assert (
        resultado[0][0],
        resultado[1][0],
        resultado[2][0],
        resultado[3][0],
        resultado[4][0],
        resultado[5][0],
    ) == (
        "Sportivo",
        "Alvear",
        "Boca Unidos",
        "Camba Cua",
        "Curupay",
        "Mandiyu",
    )


def test_ca3_ignora_goles_null_pero_mantiene_el_equipo_en_la_tabla():
    # Dado
    base = _base_con_partidos([
        (1, "Alvear", "Curupay", 1, 0),
        (2, "Sportivo", "Alvear", None, None),
    ])
    # Cuando
    resultado = tabla_posiciones(base)
    # Entonces
    assert resultado == [
        ("Alvear", 1, 1, 0, 0, 1, 0, 1, 3),
        ("Sportivo", 0, 0, 0, 0, 0, 0, 0, 0),
        ("Curupay", 1, 0, 0, 1, 0, 1, -1, 0),
    ]


