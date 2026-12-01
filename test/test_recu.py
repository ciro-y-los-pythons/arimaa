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
        self.assertEqual(j2.tablero, j1.tablero)


    def test_copiar_juego_ok_2(self):
        j1 = Juego(tablero_8x8_una_pieza(), DORADO, 2)
        j2 = Juego(tablero_8x8_sin_conejos_dorados(), DORADO, 2)


        res: dict[Posicion, Casilla] = copiar_juego(j1, j2)
        res_esperado: dict[Posicion, Casilla] = {
            (1,0): Pieza(CONEJO, PLATEADO), 
            (3,5): VACIA,
            (4,4): Pieza(GATO, PLATEADO), 
            (5,1): Pieza(CABALLO, DORADO), 
            (7,7): Pieza(CABALLO, PLATEADO)
        }

        self.assertEqual(res, res_esperado)
        self.assertEqual(j2.tablero, j1.tablero)


# TEST #55 - Extras
class test_es_captura(unittest.TestCase):
    def test_es_captura(self):
        j = Juego(tablero_8x8_una_pieza(), DORADO, 2)
        m = Movimiento(MOVER_A_SECAS, Posicion(3, 5), [NORTE])

        self.assertFalse(es_captura(j, m))
    
    def test_es_captura_con_mas_piezas(self):
        j = Juego(tablero_8x8_sin_conejos_dorados(), PLATEADO, 2)
        m = Movimiento(MOVER_A_SECAS, Posicion(1, 0), [NORTE])

        self.assertFalse(es_captura(j, m))


# TEST #55 - Extras
class test_numero_piezas(unittest.TestCase):
    def test_numero_piezas(self):
        j = Juego(tablero_8x8_sin_conejos_dorados(), DORADO, 2)

        self.assertEqual(numero_piezas(j.tablero, DORADO), 1)
        self.assertEqual(numero_piezas(j.tablero, PLATEADO), 3)


# TEST #55 - Extras
class test_todas_las_posibles_capturas(unittest.TestCase):
    def test_todas_las_posibles_capturas(self):
        tablero = leer_tablero(
        [
            "--------",  # 7
            "--------",  # 6
            "--------",  # 5
            "--------",  # 4
            "--------",  # 3
            "----r---",  # 2
            "----E---",  # 1
            "--------",  # 0
            # 01234567
        ]
        )
        turno = DORADO
        pasos_consumidos = 0

        lista_resultado = todas_las_posibles_capturas(Juego(tablero,turno,pasos_consumidos))
        lista_esperada = [Movimiento(EMPUJAR,(1,4),[NORTE,ESTE])]

        self.assertEqual(lista_resultado, lista_esperada)


if __name__ == "__main__":
    unittest.main(verbosity=2)

