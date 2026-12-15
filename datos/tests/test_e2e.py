import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parent.parent / "liga.py"


@pytest.mark.e2e
def test_el_script_corre_de_punta_a_punta():
    salida = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True)

    assert "Fecha 1: 10 goles" in salida.stdout


@pytest.mark.e2e
def test_hu1_muestra_tabla_de_posiciones_en_salida():
    salida = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True)

    assert "Tabla de posiciones:" in salida.stdout
    assert "pts (PJ" in salida.stdout
