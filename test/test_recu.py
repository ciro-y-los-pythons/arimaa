import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))


from template.definiciones import *
from src.arimaa import *
from test.ejemplos.tableros import *


# TEST #54 - Extra
class test_copiar_juego(unittest.TestCase):
    def test_copiar_juego_ok(self):
        j1 = Juego(tablero_8x8_vacio(), PLATEADO, 0)
        j2 = Juego(tablero_8x8_vacio(), PLATEADO, 0)


        res: dict[Posicion, Casilla] = copiar_juego(j1, j2)
        res_esperado: dict[Posicion, Casilla] = {}


        self.assertEqual(res, res_esperado)


    def test_copiar_juego_ok_2(self):
        j1 = Juego(tablero_8x8_una_pieza(), DORADO, 2)
        j2 = Juego(tablero_8x8_una_pieza(), DORADO, 2)


        res: dict[Posicion, Casilla] = copiar_juego(j1, j2)
        res_esperado: dict[Posicion, Casilla] = {}


        self.assertEqual(res, res_esperado)


if __name__ == "__main__":
    unittest.main(verbosity=2)

