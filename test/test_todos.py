"""
Archivo general de tests (Explota de Exceptions, no es muy recomendable ejecutarlo)
Ejecutable con: python3 -m unittest test.test_todos
"""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))

from src.arimaa import *
from test.ejemplos.tableros import *

"""
Las piezas se representan con las siguientes letras:
  E : elefante
  M : camello
  H : caballo
  D : perro
  C : gato
  R : ratón
donde
  mayúscula : dorado
  minúscula : plateado
"""

#### Funciones del Template


class test_son_posiciones_vecinas(unittest.TestCase):
    def test_vecinas_misma_fila(self):
        self.assertTrue(son_posiciones_vecinas(Posicion(0, 0), Posicion(0, 1)))
    def test_vecinas_misma_columna(self):
        self.assertTrue(son_posiciones_vecinas(Posicion(0, 0), Posicion(1, 0)))
    def test_misma_fila_no_vecinas(self):
        self.assertFalse(son_posiciones_vecinas(Posicion(0, 0), Posicion(0, 2)))
    def test_misma_columna_no_vecinas(self):
        self.assertFalse(son_posiciones_vecinas(Posicion(0, 0), Posicion(2, 0)))
    def test_diagonal_no_vecinas(self):
        self.assertFalse(son_posiciones_vecinas(Posicion(0, 0), Posicion(1, 1)))
    def test_misma_posicion_no_vecinas(self):
        self.assertFalse(son_posiciones_vecinas(Posicion(0, 0), Posicion(0, 0)))


#### Ejercicio 1
# test_cases: 24/24
# date_checked: 30/10, 09:50


class test_tablero_bien_formado(unittest.TestCase):
    def test_8x8_lleno(self):
        t = tablero_8x8_inicial_ejemplo()
        self.assertTrue(tablero_bien_formado(t))
    def test_8x8_vacio(self):
        t = tablero_8x8_vacio()
        self.assertTrue(tablero_bien_formado(t))
    def test_8x8_mal_en_fila(self):
        t = tablero_mal_formado_filas_ejemplo()
        self.assertFalse(tablero_bien_formado(t))
    def test_8x8_mal_en_columna(self):
        t = tablero_mal_formado_columnas_ejemplo()
        self.assertFalse(tablero_bien_formado(t))


class test_posicion_en_tablero(unittest.TestCase):
    def test_posicion_valida_minimo(self):
        pos = Posicion(0, 0)
        self.assertTrue(posicion_en_tablero(pos))
    def test_posicion_valida_maximo(self):
        pos = Posicion(7, 7)
        self.assertTrue(posicion_en_tablero(pos))
    def test_posicion_col_pasa_min(self):
        pos = Posicion(1, -1)
        self.assertFalse(posicion_en_tablero(pos))
    def test_posicion_col_pasa_max(self):
        pos = Posicion(1, 8)
        self.assertFalse(posicion_en_tablero(pos))
    def test_posicion_row_pasa_min(self):
        pos = Posicion(-1, 1)
        self.assertFalse(posicion_en_tablero(pos))
    def test_posicion_row_pasa_max(self):
        pos = Posicion(8, 1)
        self.assertFalse(posicion_en_tablero(pos))
    def test_posicion_todo_invalido_min(self):
        pos = Posicion(-1, -1)
        self.assertFalse(posicion_en_tablero(pos))
    def test_posicion_todo_invalido_max(self):
        pos = Posicion(8, 8)
        self.assertFalse(posicion_en_tablero(pos))


class test_movimiento_bien_formado(unittest.TestCase):
    def test_movimiento_no_esta_en_tablero(self):
        self.assertFalse(
            movimiento_bien_formado(Movimiento(MOVER_A_SECAS, Posicion(9, -1), [NORTE]))
        )
    def test_movimiento_mover_a_secas_con_un_paso(self):
        self.assertTrue(
            movimiento_bien_formado(Movimiento(MOVER_A_SECAS, Posicion(0, 1), [NORTE]))
        )
    def test_movimiento_mover_a_secas_con_dos_pasos(self):
        self.assertFalse(
            movimiento_bien_formado(Movimiento(MOVER_A_SECAS, Posicion(2, 3), [NORTE,SUR]))
        )
    def test_movimiento_empujar_con_dos_pasos(self):
        self.assertTrue(
            movimiento_bien_formado(Movimiento(EMPUJAR, Posicion(0, 1), [NORTE,ESTE]))
        )
    def test_movimiento_empujar_con_un_paso(self):
        self.assertFalse(
            movimiento_bien_formado(Movimiento(EMPUJAR, Posicion(0, 1), [NORTE]))
        )
    def test_movimiento_arrastrar_con_dos_pasos(self):
        self.assertTrue(
            movimiento_bien_formado(Movimiento(ARRASTRAR, Posicion(0, 1), [NORTE,ESTE]))
        )
    def test_movimiento_arrastrar_con_un_paso(self):
        self.assertFalse(
            movimiento_bien_formado(Movimiento(ARRASTRAR, Posicion(0, 1), [NORTE]))
        )
    def test_excede_cantidad_de_pasos_por_movimiento(self):
        self.assertFalse(
            movimiento_bien_formado(Movimiento(ARRASTRAR, Posicion(0, 1), [NORTE,NORTE,SUR]))
        )


class test_juego_bien_formado(unittest.TestCase):
    def test_juego_valido_minimo(self):
        j = Juego(tablero_8x8_vacio(), DORADO, 0)
        self.assertTrue(juego_bien_formado(j))
    def test_juego_valido_maximo(self):
        j = Juego(tablero_8x8_vacio(), DORADO, 3)
        self.assertTrue(juego_bien_formado(j))
    def test_juego_invalido_pasos_negativos(self):
        j = Juego(tablero_8x8_vacio(), DORADO, -1)
        self.assertFalse(juego_bien_formado(j))
    def test_juego_invalido_pasos_excedidos(self):
        j = Juego(tablero_8x8_vacio(), DORADO, 4)
        self.assertFalse(juego_bien_formado(j))
    def test_juego_invalido_tablero_mal(self):
        j = Juego(tablero_mal_formado_filas_ejemplo(), DORADO, 0)
        self.assertFalse(juego_bien_formado(j))


#### Ejercicio 2
# test_cases: 20/20
# date_checked: 30/10, 10:16


class test_posicion_vecina_hacia(unittest.TestCase):
    def test_sur(self):
        pos = Posicion(fila=5, columna=3)
        res = posicion_vecina_hacia(pos, SUR)
        self.assertEqual(res, Posicion(fila=4, columna=3))
    def test_norte(self):
        pos = Posicion(fila=5, columna=3)
        res = posicion_vecina_hacia(pos, NORTE)
        self.assertEqual(res, Posicion(fila=6, columna=3))
    def test_este(self):
        pos = Posicion(fila=5, columna=3)
        res = posicion_vecina_hacia(pos, ESTE)
        self.assertEqual(res, Posicion(fila=5, columna=4))
    def test_oeste(self):
        pos = Posicion(fila=5, columna=3)
        res = posicion_vecina_hacia(pos, OESTE)
        self.assertEqual(res, Posicion(fila=5, columna=2))


class test_casilla_en_posicion(unittest.TestCase):
    def test_casilla_en_posicion(self):
        t = tablero_8x8_inicial_ejemplo()
        self.assertEqual(casilla_en_posicion(t, Posicion(0, 0)), Pieza(CABALLO, DORADO))


class test_hay_casilla_vacia(unittest.TestCase):
    def test_casilla_vacia(self):
        t = tablero_8x8_inicial_ejemplo()
        self.assertTrue(hay_casilla_vacia(t, Posicion(2, 1)))
    def test_casilla_no_vacia(self):
        t = tablero_8x8_inicial_ejemplo()
        self.assertFalse(hay_casilla_vacia(t, Posicion(0, 0)))


class test_hay_figura_de_color(unittest.TestCase):
    def test_posicion_invalida(self):
        t = tablero_8x8_inicial_ejemplo()
        pos = Posicion(8, 8)
        f = CABALLO
        col = DORADO
        self.assertFalse(hay_figura_de_color(t, pos, f, col))
    def test_casilla_vacia(self):
        t = tablero_8x8_inicial_ejemplo()
        pos = Posicion(2, 2)
        f = CABALLO
        col = DORADO
        self.assertFalse(hay_figura_de_color(t, pos, f, col))
    def test_diferente_color(self):
        t = tablero_8x8_inicial_ejemplo()
        pos = Posicion(7, 0)
        f = CABALLO
        col = DORADO
        self.assertFalse(hay_figura_de_color(t, pos, f, col))
    def test_diferente_figura(self):
        t = tablero_8x8_inicial_ejemplo()
        pos = Posicion(0, 0)
        f = GATO
        col = DORADO
        self.assertFalse(hay_figura_de_color(t, pos, f, col))
    def test_diferente_pieza(self):
        t = tablero_8x8_inicial_ejemplo()
        pos = Posicion(7, 1)
        f = CABALLO
        col = DORADO
        self.assertFalse(hay_figura_de_color(t, pos, f, col))
    def test_misma_pieza(self):
        t = tablero_8x8_inicial_ejemplo()
        pos = Posicion(0, 0)
        f = CABALLO
        col = DORADO
        self.assertTrue(hay_figura_de_color(t, pos, f, col))


class test_hay_pieza_de_color(unittest.TestCase):
    def test_hay_pieza_de_color_ok(self):
        t = tablero_8x8_inicial_ejemplo()
        self.assertTrue(hay_pieza_de_color(t, Posicion(1, 4), DORADO))
    def test_no_hay_pieza_del_color(self):
        t = tablero_8x8_inicial_ejemplo()
        pos = Posicion(5, 1)
        self.assertFalse(hay_pieza_de_color(t, pos, PLATEADO))


#### Ejercicio 3
# test_cases: 18/18
# date_checked: 30/10, 11:17


class test_hay_casilla_vacia_hacia(unittest.TestCase):
    def test_hay_casilla_vacia_hacia(self):
        t = tablero_8x8_empezando()
        pos = Posicion(0, 0)
        self.assertTrue(hay_casilla_vacia_hacia(t, pos, NORTE))
    def test_no_hay_casilla_vacia_hacia(self):
        t = tablero_8x8_empezando()
        pos = Posicion(2, 0)
        self.assertFalse(hay_casilla_vacia_hacia(t, pos, NORTE))

class test_hay_pieza(unittest.TestCase):
    def test_hay_pieza(self):
        t = tablero_8x8_inicial_ejemplo()
        pos = Posicion(0, 0)
        self.assertTrue(hay_pieza(t, pos))
    def test_no_hay_pieza(self):
        t = tablero_8x8_inicial_ejemplo()
        pos = Posicion(2, 2)
        self.assertFalse(hay_pieza(t, pos))

class test_hay_pieza_amiga_hacia(unittest.TestCase):
    def test_hay_pieza_amiga(self):
        t = tablero_8x8_piezas_en_todas_las_trampas_pero_con_amigas()
        pos = Posicion(2, 6)
        d = OESTE
        self.assertTrue(hay_pieza_amiga_hacia(t,pos,d))
    def test_no_hay_pieza_amiga(self):
        t = tablero_8x8_piezas_en_todas_las_trampas_sin_amigas_1()
        pos = Posicion(2, 6)
        d = OESTE
        self.assertFalse(hay_pieza_amiga_hacia(t,pos,d))
    def test_no_hay_pieza_en_posicion_indicada(self):
        t = tablero_8x8_piezas_en_todas_las_trampas_sin_amigas_1()
        pos = Posicion(2, 7)
        d = OESTE
        self.assertFalse(hay_pieza_amiga_hacia(t,pos,d))
    def test_posicion_fuera_de_tablero(self):
        t = tablero_8x8_piezas_en_todas_las_trampas_sin_amigas_1()
        pos = Posicion(1, 7)
        d = ESTE
        self.assertFalse(hay_pieza_amiga_hacia(t,pos,d))

class test_hay_pieza_amiga_vecina(unittest.TestCase):
    def test_hay_pieza_amiga_vecina(self):
        t = tablero_8x8_ya_empezado()
        pos = Posicion(2, 5)
        self.assertTrue(hay_pieza_amiga_vecina(t, pos))
    def test_no_hay_pieza_amiga_vecina(self):
        t = tablero_8x8_ya_empezado()
        pos = Posicion(7, 0)
        self.assertFalse(hay_pieza_amiga_vecina(t, pos))


class test_hay_pieza_enemiga_mas_debil_hacia(unittest.TestCase):
    def test_hay_pieza_enemiga_mas_debil_hacia(self):
        t = tablero_8x8_ya_empezado()
        pos = Posicion(4, 5)
        self.assertTrue(hay_pieza_enemiga_mas_debil_hacia(t, pos, SUR))
    def test_no_hay_pieza_enemiga_mas_debil_hacia(self):
        t = tablero_8x8_ya_empezado()
        pos = Posicion(3, 5)
        self.assertFalse(hay_pieza_enemiga_mas_debil_hacia(t, pos, NORTE))
    def test_hay_pieza_enemiga_igual_de_fuerte_hacia(self):
        t = tablero_8x8_ya_empezado()
        pos = Posicion(5, 3)
        self.assertFalse(hay_pieza_enemiga_mas_debil_hacia(t, pos, OESTE))


class test_hay_pieza_enemiga_mas_fuerte_hacia(unittest.TestCase):
    def test_hay_pieza_enemiga_mas_fuerza_hacia(self):
        t = tablero_8x8_ya_finalizando()
        pos = Posicion(3, 4)
        d = NORTE
        pos_norte = posicion_vecina_hacia(pos, d)
        self.assertTrue(hay_pieza(t, pos))
        self.assertTrue(hay_pieza(t, pos_norte))
        self.assertEqual(pos_norte, Posicion(4, 4))
        self.assertTrue(hay_pieza_enemiga_mas_fuerte_hacia(t, pos, d))
    def test_no_hay_pieza_enemiga_hacia(self):
        t = tablero_8x8_empezando()
        pos = Posicion(3, 0)
        d = NORTE
        self.assertFalse(hay_pieza_enemiga_mas_fuerte_hacia(t, pos, d))
    def test_hay_pieza_enemiga_de_misma_fuerza_hacia(self):
        t = tablero_8x8_empezando()
        pos = Posicion(3, 3)
        d = NORTE
        self.assertFalse(hay_pieza_enemiga_mas_fuerte_hacia(t, pos, d))
    def test_exception_no_hay_pieza_propia(self):
        t = tablero_8x8_ya_finalizando()
        pos = Posicion(1, 1)
        d = NORTE
        self.assertFalse(hay_pieza_enemiga_mas_fuerte_hacia(t, pos, d))


class test_hay_pieza_enemiga_mas_fuerte_vecina(unittest.TestCase):
    def test_hay_pieza_enemiga_mas_fuerte_vecina(self):
        t = tablero_8x8_ya_finalizando()
        pos = Posicion(3, 4)
        d = NORTE
        pos_norte = posicion_vecina_hacia(pos, d)
        self.assertTrue(hay_pieza(t, pos))
        self.assertTrue(hay_pieza(t, pos_norte))
        self.assertEqual(pos_norte, Posicion(4, 4))
        self.assertTrue(hay_pieza_enemiga_mas_fuerte_vecina(t, pos))
    def test_no_hay_pieza_enemiga_vecina(self):
        t = tablero_8x8_empezando()
        pos = Posicion(3, 0)
        self.assertFalse(hay_pieza_enemiga_mas_fuerte_vecina(t, pos))
    def test_hay_pieza_enemiga_vecina_de_misma_fuerza(self):
        t = tablero_8x8_empezando()
        pos = Posicion(3, 3)
        self.assertFalse(hay_pieza_enemiga_mas_fuerte_vecina(t, pos))
    def test_hay_pieza_enemiga_vecina_de_menor_fuerza(self):
        t = tablero_8x8_ya_empezado()
        pos = Posicion(1, 4)
        self.assertFalse(hay_pieza_enemiga_mas_fuerte_vecina(t, pos))


class test_hay_pieza_congelada(unittest.TestCase):
    def test_hay_pieza_congelada(self):
        t = leer_tablero(
            [
                "--d--H-D",  # 7
                "-hMc--r-",  # 6
                "--r--C-H",  # 5
                "--------",  # 4
                "-CeD----",  # 3
                "---R----",  # 2
                "--------",  # 1
                "--------",  # 0
                # 01234567
            ]
        )
        pos = Posicion(6, 1)

        self.assertTrue(hay_pieza_congelada(t, pos))

    def test_no_hay_pieza_en_pos(self):
        t = tablero_8x8_ya_empezado()
        pos = Posicion(4, 2)

        self.assertFalse(hay_pieza_congelada(t, pos))

    def test_enemiga_no_es_mas_fuerte(self):
        t = tablero_8x8_ya_empezado()
        pos = Posicion(5, 4)

        self.assertFalse(hay_pieza_congelada(t, pos))

    def test_hay_enemiga_pero_tambien_amiga(self):
        t = tablero_8x8_no_congelada_por_amiga()
        pos = Posicion(2, 4)

        self.assertFalse(hay_pieza_congelada(t, pos))


#### Ejercicio 4
# test_cases: 29/29
# date_checked: 30/10, 19:19

# TEST #17 - Auxiliar
class test_direccion_de_movimiento_habilitada(unittest.TestCase):
    def test_conejo_dorado_puede_mover_al_norte(self):
        t = tablero_8x8_inicial_ejemplo()
        pos = Posicion(1,3)
        d = NORTE
        self.assertTrue(direccion_de_movimiento_habilitada(t,pos,d))
    def test_conejo_plateado_puede_mover_al_sur(self):
        t = tablero_8x8_inicial_ejemplo()
        pos = Posicion(6,3)
        d = SUR
        self.assertTrue(direccion_de_movimiento_habilitada(t,pos,d))
    def test_conejo_dorado_no_puede_mover_al_sur(self):
        t = tablero_8x8_inicial_ejemplo()
        pos = Posicion(1,3)
        d = SUR
        self.assertFalse(direccion_de_movimiento_habilitada(t,pos,d))
    def test_conejo_plateado_no_puede_mover_al_norte(self):
        t = tablero_8x8_inicial_ejemplo()
        pos = Posicion(6,3)
        d = NORTE
        self.assertFalse(direccion_de_movimiento_habilitada(t,pos,d))
    def test_no_es_conejo_y_puede_mover(self):
        t = tablero_8x8_ya_finalizando_v2()
        pos = Posicion(5,1)
        d = NORTE
        self.assertTrue(direccion_de_movimiento_habilitada(t,pos,d))
    def test_no_existe_pieza_en_posicion(self):
        t = tablero_8x8_inicial_ejemplo()
        pos = Posicion(4,5)
        d = NORTE
        self.assertFalse(direccion_de_movimiento_habilitada(t,pos,d))

# TEST #18 - Auxiliar
class test_puede_mover_a_secas(unittest.TestCase):
    def test_casilla_esta_vacia(self):
        t = tablero_8x8_inicial_ejemplo()
        pos = Posicion(1,4)
        d = NORTE
        self.assertTrue(puede_mover_a_secas(t,pos,d))
    def test_casilla_no_esta_vacia(self):
        t = tablero_8x8_inicial_ejemplo()
        pos = Posicion(0,0)
        d = NORTE
        self.assertFalse(puede_mover_a_secas(t,pos,d))

# TEST #19 - Auxiliar
class test_puede_arrastrar(unittest.TestCase):
    def test_puede_arrastrar_ok(self):
        t = leer_tablero(
            [
                "--------",  # 7
                "--------",  # 6
                "--------",  # 5
                "----E---",  # 4
                "----r---",  # 3
                "--------",  # 2
                "--------",  # 1
                "--------",  # 0
                # 01234567
            ]
        )
        pos = Posicion(4,4)
        d = NORTE
        d_arrastre = NORTE
        self.assertTrue(puede_arrastrar(t,pos,d,d_arrastre))
    def test_casilla_destino_ocupada(self):
        t = leer_tablero(
            [
                "--------",  # 7
                "--------",  # 6
                "----c---",  # 5
                "----E---",  # 4
                "----r---",  # 3
                "--------",  # 2
                "--------",  # 1
                "--------",  # 0
                # 01234567
            ]
        )
        pos = Posicion(4,4)
        d = NORTE
        d_arrastre = NORTE
        self.assertFalse(puede_arrastrar(t,pos,d,d_arrastre))
    def test_pieza_es_amiga_no_enemiga(self):
        t = leer_tablero(
            [
                "--------",  # 7
                "--------",  # 6
                "--------",  # 5
                "----E---",  # 4
                "----R---",  # 3
                "--------",  # 2
                "--------",  # 1
                "--------",  # 0
                # 01234567
            ]
        )
        pos = Posicion(4,4)
        d = NORTE
        d_arrastre = NORTE
        self.assertFalse(puede_arrastrar(t,pos,d,d_arrastre))
    def test_enemigo_es_mas_fuerte_o_igual(self):
        t = leer_tablero(
            [
                "--------",  # 7
                "--------",  # 6
                "--------",  # 5
                "----D---",  # 4
                "----m---",  # 3
                "--------",  # 2
                "--------",  # 1
                "--------",  # 0
                # 01234567
            ]
        )
        pos = Posicion(4,4)
        d = NORTE
        d_arrastre = NORTE
        self.assertFalse(puede_arrastrar(t,pos,d,d_arrastre))
    def test_no_hay_pieza_en_direccion_de_arrastre(self):
        t = leer_tablero(
            [
                "--------",  # 7
                "--------",  # 6
                "--------",  # 5
                "----E---",  # 4
                "--------",  # 3
                "--------",  # 2
                "--------",  # 1
                "--------",  # 0
                # 01234567
            ]
        )
        pos = Posicion(4,4)
        d = NORTE
        d_arrastre = NORTE
        self.assertFalse(puede_arrastrar(t,pos,d,d_arrastre))

# TEST #20 - Auxiliar
class test_puede_empujar(unittest.TestCase):
    def test_puede_empujar_ok(self):
        t = leer_tablero(
            [
                "--------",  # 7
                "--------",  # 6
                "----r---",  # 5
                "----E---",  # 4
                "--------",  # 3
                "--------",  # 2
                "--------",  # 1
                "--------",  # 0
                # 01234567
            ]
        )
        pos = Posicion(4,4)
        d = NORTE
        d_empuje = ESTE
        self.assertTrue(puede_empujar(t,pos,d,d_empuje))
    def test_casilla_destino_ocupada(self):
        t = leer_tablero(
            [
                "--------",  # 7
                "--------",  # 6
                "----rc--",  # 5
                "----E---",  # 4
                "--------",  # 3
                "--------",  # 2
                "--------",  # 1
                "--------",  # 0
                # 01234567
            ]
        )
        pos = Posicion(4,4)
        d = NORTE
        d_empuje = ESTE
        self.assertFalse(puede_empujar(t,pos,d,d_empuje))
    def test_pieza_es_amiga(self):
        t = leer_tablero(
            [
                "--------",  # 7
                "--------",  # 6
                "----R---",  # 5
                "----E---",  # 4
                "--------",  # 3
                "--------",  # 2
                "--------",  # 1
                "--------",  # 0
                # 01234567
            ]
        )
        pos = Posicion(4,4)
        d = NORTE
        d_empuje = ESTE
        self.assertFalse(puede_empujar(t,pos,d,d_empuje))
    def test_enemigo_mas_fuerte_o_igual(self):
        t = leer_tablero(
            [
                "--------",  # 7
                "--------",  # 6
                "----m---",  # 5
                "----D---",  # 4
                "--------",  # 3
                "--------",  # 2
                "--------",  # 1
                "--------",  # 0
                # 01234567
            ]
        )
        pos = Posicion(4,4)
        d = NORTE
        d_empuje = ESTE
        self.assertFalse(puede_empujar(t,pos,d,d_empuje))
    def test_no_hay_pieza_para_empujar(self):
        t = leer_tablero(
            [
                "--------",  # 7
                "--------",  # 6
                "--------",  # 5
                "----E---",  # 4
                "--------",  # 3
                "--------",  # 2
                "--------",  # 1
                "--------",  # 0
                # 01234567
            ]
        )
        pos = Posicion(4,4)
        d = NORTE
        d_empuje = ESTE
        self.assertFalse(puede_empujar(t,pos,d,d_empuje))

# TEST #21 - Auxiliar
class test_puede_realizar_accion(unittest.TestCase):
    """
    Requiere: {tablero_bien_formado(t) ∧ movimiento_bien_formado(m)}
    Por lo tanto no se evalúa cuando el tablero o el movimiento están mal formados.
    """
    def test_puede_mover_a_secas(self):
        t = leer_tablero(
            [
                "--------",  # 7
                "--------",  # 6
                "--------",  # 5
                "----E---",  # 4
                "--------",  # 3
                "--------",  # 2
                "--------",  # 1
                "--------",  # 0
                # 01234567
            ]
        )
        m = Movimiento(MOVER_A_SECAS,Posicion(4,4),[NORTE])
        self.assertTrue(puede_realizar_accion(t,m))
    def test_no_puede_mover_a_secas(self):
        t = leer_tablero(
            [
                "--------",  # 7
                "--------",  # 6
                "----c---",  # 5
                "----E---",  # 4
                "--------",  # 3
                "--------",  # 2
                "--------",  # 1
                "--------",  # 0
                # 01234567
            ]
        )
        m = Movimiento(MOVER_A_SECAS,Posicion(4,4),[NORTE])
        self.assertFalse(puede_realizar_accion(t,m))
    def test_puede_arrastrar(self):
        t = leer_tablero(
            [
                "--------",  # 7
                "--------",  # 6
                "--------",  # 5
                "----E---",  # 4
                "----r---",  # 3
                "--------",  # 2
                "--------",  # 1
                "--------",  # 0
                # 01234567
            ]
        )
        m = Movimiento(ARRASTRAR,Posicion(4,4),[NORTE,NORTE])
        self.assertTrue(puede_realizar_accion(t,m))
    def test_puede_empujar(self):
        t = leer_tablero(
            [
                "--------",  # 7
                "--------",  # 6
                "----r---",  # 5
                "----E---",  # 4
                "--------",  # 3
                "--------",  # 2
                "--------",  # 1
                "--------",  # 0
                # 01234567
            ]
        )
        m = Movimiento(EMPUJAR,Posicion(4,4),[NORTE,ESTE])
        self.assertTrue(puede_realizar_accion(t,m))
    def test_no_puede_empujar(self):
        t = leer_tablero(
            [
                "--------",  # 7
                "--------",  # 6
                "----rc--",  # 5
                "----E---",  # 4
                "--------",  # 3
                "--------",  # 2
                "--------",  # 1
                "--------",  # 0
                # 01234567
            ]
        )
        m = Movimiento(EMPUJAR,Posicion(4,4),[NORTE,ESTE])
        self.assertFalse(puede_realizar_accion(t,m))

# TEST #22 - Problema
class test_puede_realizar_movimiento(unittest.TestCase):
    """
    Requiere: {juego_bien_formado(j) ∧ movimiento_bien_formado(m)}
    Por lo tanto no se evalúa cuando el juego o el movimiento están mal formados.
    """
    def test_movimiento_todo_ok(self):
        t = leer_tablero(
            [
                "--------",  # 7
                "--------",  # 6
                "--------",  # 5
                "----E---",  # 4
                "--------",  # 3
                "--------",  # 2
                "--------",  # 1
                "--------",  # 0
                # 01234567
            ]
        )
        j = Juego(t,DORADO,0)
        m = Movimiento(MOVER_A_SECAS,Posicion(4,4),[NORTE])
        self.assertTrue(puede_realizar_movimiento(j,m))
    def test_pieza_no_es_del_color_del_turno(self):
        t = leer_tablero(
            [
                "--------",  # 7
                "--------",  # 6
                "--------",  # 5
                "----E---",  # 4
                "--------",  # 3
                "--------",  # 2
                "--------",  # 1
                "--------",  # 0
                # 01234567
            ]
        )
        j = Juego(t,PLATEADO,0)
        m = Movimiento(MOVER_A_SECAS,Posicion(4,4),[NORTE])
        self.assertFalse(puede_realizar_movimiento(j,m))
    def test_pieza_congelada(self):
        t = leer_tablero(
            [
                "--------",  # 7
                "--------",  # 6
                "--------",  # 5
                "----d---",  # 4
                "----R---",  # 3
                "--------",  # 2
                "--------",  # 1
                "--------",  # 0
                # 01234567
            ]
        )
        j = Juego(t,DORADO,0)
        m = Movimiento(MOVER_A_SECAS,Posicion(4,3),[SUR])
        self.assertFalse(puede_realizar_movimiento(j,m))
    def test_direccion_no_habilitada(self):
        t = leer_tablero(
            [
                "--------",  # 7
                "--------",  # 6
                "--------",  # 5
                "----R---",  # 4
                "--------",  # 3
                "--------",  # 2
                "--------",  # 1
                "--------",  # 0
                # 01234567
            ]
        )
        j = Juego(t,DORADO,0)
        m = Movimiento(MOVER_A_SECAS,Posicion(4,4),[SUR])
        self.assertFalse(puede_realizar_movimiento(j,m))
    def test_supera_limite_de_pasos(self):
        t = leer_tablero(
            [
                "--------",  # 7
                "--------",  # 6
                "--------",  # 5
                "----E---",  # 4
                "----r---",  # 3
                "--------",  # 2
                "--------",  # 1
                "--------",  # 0
                # 01234567
            ]
        )
        j = Juego(t,DORADO,3)
        m = Movimiento(ARRASTRAR,Posicion(4,4),[NORTE,NORTE])
        self.assertFalse(puede_realizar_movimiento(j,m))
    def test_accion_no_valida(self):
        t = leer_tablero(
            [
                "--------",  # 7
                "--------",  # 6
                "----H---",  # 5
                "----E---",  # 4
                "--------",  # 3
                "--------",  # 2
                "--------",  # 1
                "--------",  # 0
                # 01234567
            ]
        )
        j = Juego(t,DORADO,0)
        m = Movimiento(MOVER_A_SECAS,Posicion(4,4),[NORTE])
        self.assertFalse(puede_realizar_movimiento(j,m))


#### Ejercicio 5
# test_cases: 24/24
# date_checked: 30/10, 20:27


# TEST #27 - Problema
class test_activar_trampas(unittest.TestCase):
    def test_activar_trampas_ok(self):
        t0 = leer_tablero(
            [
                "-eRD--rd",  # 7
                "--------",  # 6
                "H-r--E--",  # 5
                "-H--r-Cr",  # 4
                "R-------",  # 3
                "R-H--m--",  # 2
                "R-------",  # 1
                "c-D---R-",  # 0
                # 01234567
            ]
        )
        t1 = leer_tablero(
            [
                "-eRD--rd",  # 7
                "--------",  # 6
                "H-------",  # 5
                "-H--r-Cr",  # 4
                "R-------",  # 3
                "R-------",  # 2
                "R-------",  # 1
                "c-D---R-",  # 0
                # 01234567
            ]
        )
        t2 = activar_trampas(t0)
        self.assertNotEqual(t0, t1)
        self.assertEqual(t2, t1)
        self.assertTrue(tablero_bien_formado(t2))
        self.assertTrue(es_tablero_despues_de_activar_todas_las_trampas(t0,t2))

    def test_no_hay_piezas_en_trampa(self):
        t0 = tablero_8x8_inicial_ejemplo()
        t1 = tablero_8x8_inicial_ejemplo()
        t2 = activar_trampas(t0)
        self.assertEqual(t0,t1)
        self.assertEqual(t2,t1)
        self.assertTrue(tablero_bien_formado(t2))
        self.assertTrue(es_tablero_despues_de_activar_todas_las_trampas(t0,t2))

    def test_todas_tienen_amiga_vecina(self):
        t0 = tablero_8x8_piezas_en_todas_las_trampas_pero_con_amigas()
        t1 = tablero_8x8_piezas_en_todas_las_trampas_pero_con_amigas()
        t2 = activar_trampas(t0)
        self.assertEqual(t0,t1)
        self.assertEqual(t2,t1)
        self.assertTrue(tablero_bien_formado(t2))
        self.assertTrue(es_tablero_despues_de_activar_todas_las_trampas(t0,t2))

    def test_piezas_en_todas_las_trampas_sin_amigas(self):
        t0 = tablero_8x8_piezas_en_todas_las_trampas_sin_amigas_1()
        t1 = tablero_8x8_piezas_en_todas_las_trampas_sin_amigas_2()
        t2 = activar_trampas(t0)
        self.assertNotEqual(t0,t1)
        self.assertEqual(t2,t1)
        self.assertTrue(tablero_bien_formado(t2))
        self.assertTrue(es_tablero_despues_de_activar_todas_las_trampas(t0,t2))

    def test_una_sola_pieza_en_trampa(self):
        t0 = tablero_8x8_gato_plateado_en_trampa()
        t1 = tablero_8x8_gato_plateado_en_trampa_quitado()
        t2 = activar_trampas(t0)
        self.assertNotEqual(t0,t1)
        self.assertEqual(t2,t1)
        self.assertTrue(tablero_bien_formado(t2))
        self.assertTrue(es_tablero_despues_de_activar_todas_las_trampas(t0,t2))

# TEST #23 - Auxiliar
class test_tableros_coinciden_en_la_posicion(unittest.TestCase):
    def test_coinciden(self):
        t1 = tablero_8x8_inicial_ejemplo()
        t2 = tablero_8x8_inicial_ejemplo()
        pos = Posicion(0, 0)
        self.assertTrue(tableros_coinciden_en_la_posicion(t1, t2, pos))
    def test_no_coinciden(self):
        t1 = tablero_8x8_inicial_ejemplo()
        t2 = tablero_8x8_vacio()
        pos = Posicion(0, 0)
        self.assertFalse(tableros_coinciden_en_la_posicion(t1, t2, pos))

# TEST #24 - Auxiliar
class test_tableros_coinciden_salvo_en_la_posicion(unittest.TestCase):
    def test_coinciden_salvo_en_una_posicion(self):
        t1 = tablero_8x8_inicial_ejemplo()
        t2 = tablero_8x8_inicial_falta_un_conejo_dorado_en_h2()
        pos = Posicion(1,7)
        self.assertTrue(tableros_coinciden_salvo_en_la_posicion(t1,t2, pos))
    def test_coinciden_en_todas_las_posiciones(self):
        t1 = tablero_8x8_inicial_ejemplo()
        t2 = tablero_8x8_inicial_ejemplo()
        pos = Posicion(0, 0) # Indistinto, porque coinciden en todas las pos
        self.assertTrue(tableros_coinciden_salvo_en_la_posicion(t1, t2, pos))
    def test_difieren_en_posicion_no_pedida(self):
        t1 = tablero_8x8_inicial_ejemplo()
        t2 = tablero_8x8_inicial_falta_un_conejo_dorado_en_h2()
        pos = Posicion(0,0)
        self.assertFalse(tableros_coinciden_salvo_en_la_posicion(t1,t2, pos))

# TEST #25 - Auxiliar
class test_es_tablero_sacando_pieza(unittest.TestCase):
    def test_es_tablero_sacando_una_pieza_en_pos(self):
        t0 = tablero_8x8_inicial_ejemplo()
        t1 = tablero_8x8_inicial_falta_un_conejo_dorado_en_h2()
        pos = Posicion(1,7)
        self.assertTrue(es_tablero_sacando_pieza(t0,t1, pos))
    def test_es_tablero_distinto_valor_pero_no_vacia(self):
        t0 = tablero_8x8_ya_finalizando()
        t1 = tablero_8x8_ya_finalizando_v2()
        pos = Posicion(5,1)
        self.assertFalse(es_tablero_sacando_pieza(t0,t1, pos))
    def test_es_tablero_ambos_iguales(self):
        t0 = tablero_8x8_inicial_ejemplo()
        t1 = tablero_8x8_inicial_ejemplo()
        pos = Posicion(0,0) # Cualquier pos evaluada da False porque son iguales
        self.assertFalse(es_tablero_sacando_pieza(t0,t1, pos))
    def test_quitando_todas_las_piezas(self):
        t0 = tablero_8x8_inicial_ejemplo()
        t1 = tablero_8x8_vacio()
        pos = Posicion(0,0) # Cualquier pos evaluada da False porque son iguales
        self.assertFalse(tableros_coinciden_salvo_en_la_posicion(t0,t1, pos))

# TEST #26A - Auxiliar
class test_es_tablero_despues_de_activar_trampa(unittest.TestCase):
    def test_hay_amiga_y_tableros_iguales(self):
        t0 = tablero_8x8_ya_empezado()
        t1 = tablero_8x8_ya_empezado()
        pos_trampa = Posicion(2,5)
        self.assertTrue(es_tablero_despues_de_activar_trampa(t0,t1, pos_trampa))

    def test_hay_amiga_y_tableros_distintos(self):
        t0 = tablero_8x8_ya_empezado()
        t1 = tablero_8x8_ya_empezado_mueve_camello_plateado_a4()
        pos_trampa = Posicion(2,5)
        self.assertFalse(es_tablero_despues_de_activar_trampa(t0,t1, pos_trampa))

    def test_no_hay_amiga_y_se_quita_pieza(self):
        t0 = tablero_8x8_gato_plateado_en_trampa()
        t1 = tablero_8x8_gato_plateado_en_trampa_quitado()
        pos_trampa = Posicion(2,5)
        self.assertTrue(es_tablero_despues_de_activar_trampa(t0,t1, pos_trampa))

    def test_no_hay_amiga_y_no_Se_quita_pieza(self):
        t0 = tablero_8x8_gato_plateado_en_trampa()
        t1 = tablero_8x8_gato_plateado_en_trampa()
        pos_trampa = Posicion(2,5)
        self.assertFalse(es_tablero_despues_de_activar_trampa(t0,t1, pos_trampa))

# TEST #26B - Auxiliar
class test_es_tablero_despues_de_activar_todas_las_trampas(unittest.TestCase):
    def test_no_hay_piezas_en_trampa_tableros_correctos(self):
        t0 = tablero_8x8_gato_plateado_en_trampa_quitado()
        t1 = tablero_8x8_gato_plateado_en_trampa_quitado()
        self.assertTrue(es_tablero_despues_de_activar_todas_las_trampas(t0,t1))

    def test_no_hay_piezas_en_trampa_tableros_incorrectos(self):
        t0 = tablero_8x8_gato_plateado_en_trampa_quitado()
        t1 = tablero_8x8_gato_plateado_en_trampa()
        self.assertFalse(es_tablero_despues_de_activar_todas_las_trampas(t0,t1))

    def test_todas_tienen_amiga_vecina_y_tableros_iguales(self):
        t0 = tablero_8x8_piezas_en_todas_las_trampas_pero_con_amigas()
        t1 = tablero_8x8_piezas_en_todas_las_trampas_pero_con_amigas()
        self.assertTrue(es_tablero_despues_de_activar_todas_las_trampas(t0,t1))

    def test_piezas_en_todas_las_trampas_sin_amigas_y_activa_todas_las_trampas(self):
        t0 = tablero_8x8_piezas_en_todas_las_trampas_sin_amigas_1()
        t1 = tablero_8x8_piezas_en_todas_las_trampas_sin_amigas_2()
        self.assertTrue(es_tablero_despues_de_activar_todas_las_trampas(t0,t1))

    def test_piezas_en_todas_las_trampas_sin_amigas_y_no_activa_trampas(self):
        t0 = tablero_8x8_piezas_en_todas_las_trampas_sin_amigas_1()
        t1 = tablero_8x8_piezas_en_todas_las_trampas_sin_amigas_1()
        self.assertFalse(es_tablero_despues_de_activar_todas_las_trampas(t0,t1))

    def test_una_sola_pieza_en_trampa_y_se_activa(self):
        t0 = tablero_8x8_gato_plateado_en_trampa()
        t1 = tablero_8x8_gato_plateado_en_trampa_quitado()
        self.assertTrue(es_tablero_despues_de_activar_todas_las_trampas(t0,t1))

    def test_una_sola_pieza_en_trampa_y_no_se_activa(self):
        t0 = tablero_8x8_gato_plateado_en_trampa()
        t1 = tablero_8x8_gato_plateado_en_trampa()
        self.assertFalse(es_tablero_despues_de_activar_todas_las_trampas(t0,t1))


#### Ejercicio 6

# TEST #37 - Problema
class test_realizar_movimiento(unittest.TestCase):
    def test_mover_a_secas(self):
        t0 = leer_tablero(
            [
                "rrrrrrrr",  # 7
                "ccddhh-e",  # 6
                "--------",  # 5
                "---m----",  # 4
                "--------",  # 3
                "--------",  # 2
                "EMHHDDCC",  # 1
                "RRRRRRRR",  # 0
                # 01234567
            ]
        )
        tN = leer_tablero(
            [
                "rrrrrrrr",  # 7
                "ccddhh-e",  # 6
                "---m----",  # 5
                "--------",  # 4
                "--------",  # 3
                "--------",  # 2
                "EMHHDDCC",  # 1
                "RRRRRRRR",  # 0
                # 01234567
            ]
        )
        j0 = Juego(t0, PLATEADO, 0)
        jN = Juego(tN, PLATEADO, 1)
        mN = Movimiento(MOVER_A_SECAS, Posicion(4, 3), [NORTE])
        self.assertTrue(puede_realizar_movimiento(j0, mN))
        self.assertEqual(realizar_movimiento(j0, mN), jN)

    def test_mover_a_secas_con_trampa(self):
        t0 = tablero_8x8_piezas_en_todas_las_trampas_sin_amigas_1()
        tN = tablero_8x8_piezas_en_todas_las_trampas_sin_amigas_mueve_conejo()

        j0 = Juego(t0, DORADO, 0)
        jN = Juego(tN, DORADO, 1)
        mN = Movimiento(MOVER_A_SECAS, Posicion(2, 5), [NORTE])
        self.assertTrue(puede_realizar_movimiento(j0, mN))
        self.assertEqual(realizar_movimiento(j0, mN), jN)

    # ARRASTRAR
    def test_arrastrar_correctamente(self):
        t0 = leer_tablero(
            [
                "--------",  # 7
                "--------",  # 6
                "--------",  # 5
                "----E---",  # 4
                "----r---",  # 3
                "--------",  # 2
                "--------",  # 1
                "--------",  # 0
                # 01234567
            ]
        )
        tN = leer_tablero(
            [
                "--------",  # 7
                "--------",  # 6
                "----E---",  # 5
                "----r---",  # 4
                "--------",  # 3
                "--------",  # 2
                "--------",  # 1
                "--------",  # 0
                # 01234567
            ]
        )

        j0 = Juego(t0, DORADO, 0)
        jN = Juego(tN, DORADO, 2)
        mN = Movimiento(ARRASTRAR, Posicion(4, 4), [NORTE,NORTE])
        self.assertTrue(puede_realizar_movimiento(j0, mN))
        self.assertEqual(realizar_movimiento(j0, mN), jN)

    def test_arrastrar_con_trampa(self):
        t0 = leer_tablero(
            [
                "--------",  # 7
                "--------",  # 6
                "--------",  # 5
                "----E---",  # 4
                "----r---",  # 3
                "-----c--",  # 2
                "--------",  # 1
                "--------",  # 0
                # 01234567
            ]
        )
        tN = leer_tablero(
            [
                "--------",  # 7
                "--------",  # 6
                "----E---",  # 5
                "----r---",  # 4
                "--------",  # 3
                "--------",  # 2
                "--------",  # 1
                "--------",  # 0
                # 01234567
            ]
        )

        j0 = Juego(t0, DORADO, 0)
        jN = Juego(tN, DORADO, 2)
        mN = Movimiento(ARRASTRAR, Posicion(4, 4), [NORTE,NORTE])
        self.assertTrue(puede_realizar_movimiento(j0, mN))
        self.assertEqual(realizar_movimiento(j0, mN), jN)

    # EMPUJAR
    def test_empujar_correctamente(self):
        t0 = tablero_8x8_ya_empezado()
        tN = tablero_8x8_ya_empezado_camello_dorado_empuja_conejo_plateado()

        j0 = Juego(t0, DORADO, 0)
        jN = Juego(tN, DORADO, 2)
        mN = Movimiento(EMPUJAR, Posicion(1, 4), [NORTE,OESTE])
        self.assertTrue(puede_realizar_movimiento(j0, mN))
        self.assertEqual(realizar_movimiento(j0, mN), jN)


    def test_empujar_con_trampa(self):
        t0 = tablero_8x8_gato_plateado_en_trampa()
        tN = tablero_8x8_gato_plateado_en_trampa_quitado_y_perro_plateado_empuja_conejo_dorado_a_trampa()

        j0 = Juego(t0, PLATEADO, 0)
        jN = Juego(tN, PLATEADO, 2)
        mN = Movimiento(EMPUJAR, Posicion(6, 6), [SUR,OESTE])
        self.assertTrue(puede_realizar_movimiento(j0, mN))
        self.assertEqual(realizar_movimiento(j0, mN), jN)

    # CAMBIO DE TURNO
    def test_mismo_turno(self):
        t0 = tablero_8x8_empezando()
        tN = tablero_8x8_empezando_mueve_conejo_dorado_a5()
        j0 = Juego(t0, DORADO, 0)
        jN = Juego(tN, DORADO, 1)
        mN = Movimiento(MOVER_A_SECAS, Posicion(3, 0), [NORTE])

        self.assertTrue(puede_realizar_movimiento(j0, mN))
        self.assertEqual(realizar_movimiento(j0, mN), jN)


    def test_cambio_de_turno(self):
        t0 = tablero_8x8_empezando()
        tN = tablero_8x8_empezando_mueve_conejo_dorado_a5()
        j0 = Juego(t0, DORADO, 3)
        jN = Juego(tN, PLATEADO, 0)
        mN = Movimiento(MOVER_A_SECAS, Posicion(3, 0), [NORTE])

        self.assertTrue(puede_realizar_movimiento(j0, mN))
        self.assertEqual(realizar_movimiento(j0, mN), jN)


# TEST #28 - Auxiliar
class test_es_tablero_poniendo_pieza(unittest.TestCase):
    def test_se_agrega_pieza(self):
        t0 = tablero_8x8_inicial_falta_un_conejo_dorado_en_h2()
        t1 = tablero_8x8_inicial_ejemplo()
        pos = Posicion(1,7)
        f = CONEJO
        col = DORADO
        self.assertTrue(es_tablero_poniendo_pieza(t0,t1,pos,f,col))
    def test_se_cambia_pieza(self):
        t0 = tablero_8x8_ya_finalizando()
        t1 = tablero_8x8_ya_finalizando_v2()
        pos = Posicion(5,1)
        f = CABALLO
        col = DORADO
        self.assertTrue(es_tablero_poniendo_pieza(t0,t1,pos,f,col))
    def test_no_coinciden_las_piezas(self):
        # Se "agrega" un conejo dorado en t1, pero se quiere verificar por parametro un perro plateado
        t0 = tablero_8x8_inicial_falta_un_conejo_dorado_en_h2()
        t1 = tablero_8x8_inicial_ejemplo()
        pos = Posicion(1,7)
        f = PERRO
        col = PLATEADO
        self.assertFalse(es_tablero_poniendo_pieza(t0,t1,pos,f,col))
    def test_son_tableros_iguales(self):
        t1 = tablero_8x8_inicial_ejemplo()
        t2 = tablero_8x8_inicial_ejemplo()
        pos = Posicion(0,0)
        f = CABALLO
        col = DORADO
        self.assertTrue(es_tablero_poniendo_pieza(t1,t2,pos,f,col))

# TEST #29 - Auxiliar
class test_es_tablero_trasladando_pieza(unittest.TestCase):
    def test_mueve_conejo_dorado_h2_a_h3(self):
        t0 = tablero_8x8_inicial_ejemplo()
        t1 = tablero_8x8_mueve_conejo_dorado_h3()
        pos_origen = Posicion(1,7)
        pos_destino = Posicion(2,7)
        self.assertTrue(es_tablero_trasladando_pieza(t0,t1,pos_origen,pos_destino))
    def test_quita_y_no_mueve(self):
        t0 = tablero_8x8_inicial_ejemplo()
        t1 = tablero_8x8_inicial_falta_un_conejo_dorado_en_h2()
        pos_origen = Posicion(1,7)
        pos_destino = Posicion(2,7)
        self.assertFalse(es_tablero_trasladando_pieza(t0,t1,pos_origen,pos_destino))
    def test_no_hay_pieza_origen(self):
        t0 = tablero_8x8_inicial_falta_un_conejo_dorado_en_h2()
        t1 = tablero_8x8_mueve_conejo_dorado_h3()
        pos_origen = Posicion(1,7)
        pos_destino = Posicion(2,7)
        self.assertFalse(es_tablero_trasladando_pieza(t0,t1,pos_origen,pos_destino))

# TEST #30 - Auxiliar
class test_tablero_post_mover_a_secas(unittest.TestCase):
    def test_mueve_y_no_habia_piezas_en_trampa(self):
        t0 = tablero_8x8_inicial_ejemplo()
        t1 = tablero_8x8_mueve_conejo_dorado_h3()
        pos = Posicion(1,7)
        d = NORTE
        self.assertTrue(tablero_post_mover_a_secas(t0,t1,pos,d))


    def test_mueve_y_habia_piezas_en_trampa(self):
        t0 = tablero_8x8_piezas_en_todas_las_trampas_sin_amigas_1()
        t1 = tablero_8x8_piezas_en_todas_las_trampas_sin_amigas_mueve_conejo()
        pos = Posicion(2,5)
        d = NORTE
        # Mueve y se activan las trampas
        self.assertTrue(tablero_post_mover_a_secas(t0,t1,pos,d))

        # Mueve y no se activan las trampas
        casilla: Casilla = t0[pos.fila][pos.columna]
        pieza: Pieza = Pieza(casilla.figura, casilla.color)
        t2 = genera_tablero_quitando_pieza_en_posicion(t0,pos)
        t2 = genera_tablero_poniendo_pieza_en_posicion(t2, t0[pos.fila][pos.columna], posicion_vecina_hacia(pos,NORTE))
        self.assertFalse(tablero_post_mover_a_secas(t0,t2,pos,d))

    def test_mueve_fuera_del_tablero(self):
        t0 = tablero_8x8_ya_empezado()
        t1 = tablero_8x8_ya_empezado_mueve_camello_plateado_a4()
        pos = Posicion(4,0)
        d = OESTE
        self.assertFalse(tablero_post_mover_a_secas(t0,t1,pos,d))

    def test_no_puede_mover_a_secas(self):
        t0 = tablero_8x8_ya_empezado()
        t1 = tablero_8x8_ya_empezado() # Indistinto, corta cuando puede_mover_a_secas(t0,pos,d) == False
        pos = Posicion(3,5)
        d = SUR
        self.assertFalse(tablero_post_mover_a_secas(t0,t1,pos,d))

    def test_pieza_mueve_a_pos_distinta(self):
        t0 = tablero_8x8_ya_empezado()
        t1 = tablero_8x8_ya_empezado_mueve_camello_plateado_a4()
        pos = Posicion(4,0)
        d = ESTE
        self.assertFalse(tablero_post_mover_a_secas(t0,t1,pos,d))

# TEST #31 - Auxiliar
class test_tablero_post_arrastrar(unittest.TestCase):
    def test_arrastra_y_no_habia_piezas_en_trampa(self):
        t0 = tablero_8x8_ya_empezado()
        t1 = tablero_8x8_ya_empezado_caballo_dorado_arrastra_perro_plateado()
        pos = Posicion(0,6)
        d = ESTE
        d_arrastre = ESTE

        self.assertTrue(tablero_post_arrastrar(t0,t1,pos,d,d_arrastre))

    def test_arrastra_y_habia_piezas_en_trampa(self):
        t0 = tablero_8x8_gato_plateado_en_trampa()
        t1 = tablero_8x8_gato_plateado_en_trampa_quitado_caballo_arrastra_perro_plateado()
        pos = Posicion(0,6)
        d = ESTE
        d_arrastre = ESTE

        self.assertTrue(tablero_post_arrastrar(t0,t1,pos,d,d_arrastre))

    def test_posicion_hueco_fuera_de_tablero(self):
        t0 = tablero_8x8_ya_empezado()
        t1 = tablero_8x8_ya_empezado() # Indistinto, devuelve False antes de verificar el tablero
        pos = Posicion(0,6)
        d = SUR
        d_arrastre = ESTE

        self.assertFalse(tablero_post_arrastrar(t0,t1,pos,d,d_arrastre))

    def test_posicion_enemiga_fuera_de_tablero(self):
        t0 = tablero_8x8_ya_empezado()
        t1 = tablero_8x8_ya_empezado() # Indistinto, devuelve False antes de verificar el tablero
        pos = Posicion(0,6)
        d = ESTE
        d_arrastre = NORTE

        self.assertFalse(tablero_post_arrastrar(t0,t1,pos,d,d_arrastre))

    def test_posicion_origen_vacia(self):
        t0 = tablero_8x8_ya_empezado()
        t1 = tablero_8x8_ya_empezado() # Indistinto, devuelve False antes de verificar el tablero
        pos = Posicion(0,7)
        d = NORTE
        d_arrastre = NORTE

        self.assertFalse(tablero_post_arrastrar(t0,t1,pos,d,d_arrastre))

    def test_posicion_enemiga_vacia(self):
        t0 = tablero_8x8_ya_empezado()
        t1 = tablero_8x8_ya_empezado() # Indistinto, devuelve False antes de verificar el tablero
        pos = Posicion(0,6)
        d = ESTE
        d_arrastre = OESTE

        self.assertFalse(tablero_post_arrastrar(t0,t1,pos,d,d_arrastre))

# TEST #32 - Auxiliar
class test_tablero_post_empujar(unittest.TestCase):
    def test_empuja_y_no_habia_piezas_en_trampa(self):
        t0 = tablero_8x8_ya_empezado()
        t1 = tablero_8x8_ya_empezado_camello_dorado_empuja_conejo_plateado()
        pos = Posicion(1,4)
        d = NORTE
        d_empuje = OESTE

        self.assertTrue(tablero_post_empujar(t0,t1,pos,d,d_empuje))


    def test_empuja_y_habia_piezas_en_trampa(self):
        t0 = tablero_8x8_gato_plateado_en_trampa()
        t1 = tablero_8x8_gato_plateado_en_trampa_quitado_y_perro_plateado_empuja_conejo_dorado_a_trampa()
        pos = Posicion(6,6)
        d = SUR
        d_empuje = OESTE

        # Se activan las trampas
        self.assertTrue(tablero_post_empujar(t0,t1,pos,d,d_empuje))

        # No se activan las trampas
        pos_enemiga = posicion_vecina_hacia(pos,d)
        pos_hueco = posicion_vecina_hacia(pos_enemiga,d_empuje)
        casilla_enemiga: Casilla = t0[pos_enemiga.fila][pos_enemiga.columna]
        pieza_enemiga: Pieza = Pieza(casilla_enemiga.figura, casilla_enemiga.color)
        t2 = genera_tablero_quitando_pieza_en_posicion(t0,pos_enemiga)
        t2 = genera_tablero_poniendo_pieza_en_posicion(t2,pieza_enemiga,pos_hueco)
        self.assertFalse(tablero_post_empujar(t0,t2,pos,d,d_empuje))

    def test_posicion_enemiga_fuera_de_tablero(self):
        t0 = tablero_8x8_ya_empezado()
        t1 = tablero_8x8_ya_empezado() # Indistinto, devuelve False antes de verificar el tablero
        pos = Posicion(0,6)
        d = SUR
        d_empuje = OESTE

        self.assertFalse(tablero_post_empujar(t0,t1,pos,d,d_empuje))

    def test_posicion_hueco_fuera_de_tablero(self):
        t0 = tablero_8x8_ya_empezado()
        t1 = tablero_8x8_ya_empezado() # Indistinto, devuelve False antes de verificar el tablero
        pos = Posicion(0,6)
        d = OESTE
        d_empuje = SUR

        self.assertFalse(tablero_post_empujar(t0,t1,pos,d,d_empuje))

# TEST #33 - Auxiliar
class test_tablero_post_movimiento(unittest.TestCase):
    def test_mueve_a_secas(self):
        t0 = tablero_8x8_inicial_ejemplo()
        t1 = tablero_8x8_mueve_conejo_dorado_h3()
        m = Movimiento(MOVER_A_SECAS,Posicion(1,7),[NORTE])

        self.assertTrue(tablero_post_movimiento(t0,t1,m))

    def test_arrastra(self):
        t0 = tablero_8x8_ya_empezado()
        t1 = tablero_8x8_ya_empezado_caballo_dorado_arrastra_perro_plateado()
        m = Movimiento(ARRASTRAR,Posicion(0,6),[ESTE,ESTE])

        self.assertTrue(tablero_post_movimiento(t0,t1,m))

    def test_empuja(self):
        t0 = tablero_8x8_ya_empezado()
        t1 = tablero_8x8_ya_empezado_camello_dorado_empuja_conejo_plateado()
        m = Movimiento(EMPUJAR,Posicion(1,4),[NORTE,OESTE])

        self.assertTrue(tablero_post_movimiento(t0,t1,m))

# TEST #34 - Auxiliar
class test_hay_que_cambiar_de_turno(unittest.TestCase):
    def test_mover_a_secas_inicio(self):
        j = Juego(tablero_8x8_inicial_ejemplo(),DORADO,0)
        m = Movimiento(MOVER_A_SECAS,Posicion(1,1),[NORTE])
        self.assertFalse(hay_que_cambiar_de_turno(j,m))
    def test_camello_empuja_conejo_y_juego_tenia_2_pasos(self):
        j = Juego(tablero_8x8_ya_finalizando(),PLATEADO,2)
        m = Movimiento(EMPUJAR,Posicion(4,4),[SUR,SUR])
        self.assertTrue(hay_que_cambiar_de_turno(j,m))

# TEST #35 - Auxiliar
class test_juego_con_turno_posiblemente_avanzado(unittest.TestCase):
    def test_cambia_de_turno_todo_ok(self):
        j0 = Juego(tablero_8x8_ya_empezado(),DORADO,3)
        j1 = Juego(tablero_8x8_ya_empezado_mueve_camello_plateado_a4(),PLATEADO,0)
        m = Movimiento(MOVER_A_SECAS,Posicion(4,0),[SUR])
        self.assertTrue(juego_con_turno_posiblemente_avanzado(j0,j1,m))
    def test_no_cambia_de_turno_todo_ok(self):
        j0 = Juego(tablero_8x8_ya_empezado(),PLATEADO,2)
        j1 = Juego(tablero_8x8_ya_empezado_mueve_camello_plateado_a4(),PLATEADO,3)
        m = Movimiento(MOVER_A_SECAS,Posicion(4,0),[SUR])
        self.assertTrue(juego_con_turno_posiblemente_avanzado(j0,j1,m))
    def test_cambia_de_turno_pero_no_de_jugador(self):
        j0 = Juego(tablero_8x8_ya_empezado(),DORADO,3)
        j1 = Juego(tablero_8x8_ya_empezado_mueve_camello_plateado_a4(),DORADO,0)
        m = Movimiento(MOVER_A_SECAS,Posicion(4,0),[SUR])
        self.assertFalse(juego_con_turno_posiblemente_avanzado(j0,j1,m))
    def test_cambia_de_turno_pero_no_reinicia_pasos(self):
        j0 = Juego(tablero_8x8_ya_empezado(),DORADO,3)
        j1 = Juego(tablero_8x8_ya_empezado_mueve_camello_plateado_a4(),PLATEADO,4)
        m = Movimiento(MOVER_A_SECAS,Posicion(4,0),[SUR])
        self.assertFalse(juego_con_turno_posiblemente_avanzado(j0,j1,m))


# TEST #36 - Auxiliar
class test_juego_post_movimiento(unittest.TestCase):
    def test_cambia_tablero_y_turno_ok(self):
    # tablero correcto turno correcto
        j0 = Juego(tablero_8x8_ya_empezado(), DORADO, 3)
        j1 = Juego(tablero_8x8_ya_empezado_mueve_camello_plateado_a4(), PLATEADO, 0)
        m = Movimiento(MOVER_A_SECAS, Posicion(4,0), [SUR])

        self.assertTrue(juego_post_movimiento(j0, j1, m))

    def test_cambia_tablero_pero_no_turno(self):
    # tablero correcto turno incorrecto
        j0 = Juego(tablero_8x8_ya_empezado(), DORADO, 3)
        j1 = Juego(tablero_8x8_ya_empezado_mueve_camello_plateado_a4(), DORADO, 0)
        m = Movimiento(MOVER_A_SECAS, Posicion(4,0), [SUR])

        self.assertFalse(juego_post_movimiento(j0, j1, m))

    def test_no_cambia_tablero_pero_si_turno(self):
    # tablero incorrecto turno correcto
        j0 = Juego(tablero_8x8_ya_empezado(), DORADO, 3)
        j1 = Juego(tablero_8x8_ya_empezado(), PLATEADO, 0)
        m = Movimiento(MOVER_A_SECAS, Posicion(4,0), [SUR])

        self.assertFalse(juego_post_movimiento(j0, j1, m))

    def test_no_cambia_tablero_ni_turno(self):
    # tablero incorrecto turno incorrecto
        j0 = Juego(tablero_8x8_ya_empezado(), DORADO, 3)
        j1 = Juego(tablero_8x8_ya_empezado(), DORADO, 0)
        m = Movimiento(MOVER_A_SECAS, Posicion(4,0), [SUR])

        self.assertFalse(juego_post_movimiento(j0, j1, m))


#### Ejercicio 7


# TEST #46 - Auxiliar
class test_ganador_del_juego(unittest.TestCase):
    def test_ganador_es_dorado(self):
        t = tablero_8x8_gana_dorado()
        j = Juego(t,DORADO,0)
        self.assertEqual(ganador_del_juego(j), DORADO)
    def test_ganador_es_plateado(self):
        t = tablero_8x8_sin_conejos_dorados()
        j = Juego(t,PLATEADO,0)
        self.assertEqual(ganador_del_juego(j),PLATEADO)
    def test_promueve_conejo_dorado_turno_del_oponente(self):
        t = leer_tablero(
            [
                "rr----Rr",  # 7
                "c-----me",  # 6
                "---Ed-R-",  # 5
                "-M---R--",  # 4
                "---R----",  # 3
                "-rrrr---",  # 2
                "-H---DCC",  # 1
                "R-----RR",  # 0
                # 01234567
            ]
        )
        j = Juego(t, PLATEADO, 0)
        self.assertTrue(hay_ganador_determinado(j))
        self.assertEqual(ganador_del_juego(j), DORADO)

# TEST #38 - Auxiliar
class test_es_inicio_de_turno(unittest.TestCase):
    def test_inicio_de_juego(self):
        j = Juego(tablero_8x8_inicial_ejemplo(),DORADO,0)
        col = DORADO
        self.assertTrue(es_inicio_de_turno(j, col))

    def test_inicio_de_juego_no_coincide_color(self):
        j = Juego(tablero_8x8_inicial_ejemplo(),DORADO,0)
        col = PLATEADO
        self.assertFalse(es_inicio_de_turno(j, col))

    def test_ya_hay_pasos_consumidos(self):
        j = Juego(tablero_8x8_mueve_conejo_dorado_h3(),DORADO,1)
        col = DORADO
        self.assertFalse(es_inicio_de_turno(j, col))

    def test_ya_hay_pasos_consumidos_y_no_coincide_color(self):
        j = Juego(tablero_8x8_mueve_conejo_dorado_h3(),DORADO,1)
        col = PLATEADO
        self.assertFalse(es_inicio_de_turno(j, col))

# TEST #39 - Auxiliar
class test_posicion_en_fila_inicial(unittest.TestCase):
    def test_dorado_en_posicion_en_fila_inicial(self):
        pos = Posicion(0, 0)
        col = DORADO
        self.assertTrue(posicion_en_fila_inicial(pos, col))

    def test_plateado_en_posicion_en_fila_inicial(self):
        pos = Posicion(7, 0)
        col = PLATEADO
        self.assertTrue(posicion_en_fila_inicial(pos, col))

    def test_dorado_fuera_de_posicion_en_fila_inicial(self):
        pos = Posicion(3, 0)
        col = DORADO
        self.assertFalse(posicion_en_fila_inicial(pos, col))

    def test_plateado_fuera_de_posicion_en_fila_inicial(self):
        pos = Posicion(5, 0)
        col = PLATEADO
        self.assertFalse(posicion_en_fila_inicial(pos, col))

    def test_dorado_en_posicion_en_fila_inicial_enemiga(self):
        pos = Posicion(7, 0)
        col = DORADO
        self.assertFalse(posicion_en_fila_inicial(pos, col))

    def test_plateado_en_posicion_en_fila_inicial_enemiga(self):
        pos = Posicion(0, 0)
        col = PLATEADO
        self.assertFalse(posicion_en_fila_inicial(pos, col))

# TEST #40 - Auxiliar
class test_hay_conejo_en_fila_inicial_oponente(unittest.TestCase):
    def test_hay_conejo_en_fila_inicial_oponente(self):
        j = Juego(tablero_8x8_ya_empezado(), DORADO, 0)
        col = DORADO
        self.assertTrue(hay_conejo_en_fila_inicial_oponente(j, col))

    def test_no_hay_conejo_en_fila_inicial_oponente(self):
        j = Juego(tablero_8x8_inicial_ejemplo(), DORADO, 0)
        col = DORADO
        self.assertFalse(hay_conejo_en_fila_inicial_oponente(j, col))

# TEST #41 - Auxiliar
class test_hay_conejo_en_tablero(unittest.TestCase):
    def test_hay_conejo_dorado(self):
        j = Juego(tablero_8x8_ya_finalizando(),DORADO,0)
        col = DORADO
        self.assertTrue(hay_conejo_en_tablero(j, col))

    def test_no_hay_conejos(self):
        j = Juego(tablero_8x8_vacio(),DORADO,0)
        col = DORADO
        self.assertFalse(hay_conejo_en_tablero(j, col))

# TEST #42 - Auxiliar
class test_reune_condiciones_de_ganar(unittest.TestCase):
    def test_reune_condiciones_de_ganar(self):
        j = Juego(tablero_8x8_ya_empezado(), DORADO, 0)
        col = DORADO
        self.assertTrue(reune_condiciones_de_ganar(j, col))

    def test_no_reune_condiciones_de_ganar(self):
        j = Juego(tablero_8x8_sin_conejos_dorados(), DORADO, 0)
        col = DORADO
        self.assertFalse(reune_condiciones_de_ganar(j, col))

# TEST #43 - Auxiliar
class test_reune_condiciones_de_ganar_exclusivas(unittest.TestCase):
    def test_reune_condiciones_de_ganar_exclusivas(self):
        j = Juego(tablero_8x8_sin_conejos_dorados(), PLATEADO, 0)
        col = PLATEADO
        self.assertTrue(reune_condiciones_de_ganar_exclusivas(j, col))

    def test_ambos_reunen_condiciones_de_ganar(self):
        j = Juego(tablero_8x8_ya_empezado(), DORADO, 0)
        col = DORADO
        self.assertFalse(reune_condiciones_de_ganar_exclusivas(j, col))

    def test_no_reune_condiciones_de_ganar(self):
        j = Juego(tablero_8x8_sin_conejos_dorados(), DORADO, 0)
        col = DORADO
        self.assertFalse(reune_condiciones_de_ganar_exclusivas(j, col))

# TEST #44 - Auxiliar
class test_es_jugador_ganador(unittest.TestCase):
    def test_gana_en_turno_del_oponente(self):
        t = tablero_8x8_sin_conejos_dorados()
        j = Juego(t,DORADO,0)
        col = PLATEADO
        self.assertTrue(es_jugador_ganador(j,col))
    def test_gana_en_turno_propio_exclusivamente(self):
        t = tablero_8x8_sin_conejos_dorados()
        j = Juego(t,PLATEADO,0)
        col = PLATEADO
        self.assertTrue(es_jugador_ganador(j,col))
    def test_no_gana_en_inicio_turno_propio(self):
        t = tablero_8x8_inicial_ejemplo()
        j = Juego(t,DORADO,0)
        col = DORADO
        self.assertFalse(es_jugador_ganador(j,col))
    def test_no_gana_en_inicio_turno_oponente(self):
        t = tablero_8x8_inicial_ejemplo()
        j = Juego(t,DORADO,0)
        col = PLATEADO
        self.assertFalse(es_jugador_ganador(j,col))

# TEST #45 - Problema
class test_hay_ganador_determinado(unittest.TestCase):
    def test_hay_ganador_dorado(self):
        t = tablero_8x8_ya_empezado()
        j = Juego(t,DORADO,0)
        self.assertTrue(hay_ganador_determinado(j))
    def test_hay_ganador_plateado(self):
        t = tablero_8x8_sin_conejos_dorados()
        j = Juego(t,PLATEADO,0)
        self.assertTrue(hay_ganador_determinado(j))
    def test_no_hay_ganador_determinado(self):
        t = tablero_8x8_inicial_ejemplo()
        j = Juego(t,DORADO,0)
        self.assertFalse(hay_ganador_determinado(j))

# TEST #52 - Extra
class test_posiciones_de_las_piezas(unittest.TestCase):
    def test_posiciones_de_las_piezas(self):
        t = tablero_8x8_una_pieza()
        j = Juego(t,DORADO,0)

        res = {Pieza(figura=CONEJO, color=DORADO): [Posicion(fila=3, columna=5)]}
        self.assertEqual(posiciones_de_las_piezas(j), res)

    def test_tablero_vacio(self):
        j = Juego(tablero_8x8_vacio(), DORADO, 0)
        self.assertEqual(posiciones_de_las_piezas(j), {})

    def test_una_pieza(self):
        j = Juego(tablero_8x8_una_pieza(), DORADO, 0)
        res = posiciones_de_las_piezas(j)
        self.assertEqual(list(res.keys()), [Pieza(CONEJO, DORADO)])
        self.assertEqual(res[Pieza(CONEJO, DORADO)], [Posicion(3, 5)])
        self.assertNotIn(Pieza(CONEJO, PLATEADO), res)

    def test_inicial(self):
        j = Juego(tablero_8x8_inicial_ejemplo(), DORADO, 0)
        res = posiciones_de_las_piezas(j)

        esperado = {
            Pieza(CONEJO, DORADO): [Posicion(1, c) for c in range(ANCHO)],
            Pieza(CABALLO, DORADO): [Posicion(0, 0), Posicion(0, 7)],
            Pieza(GATO, DORADO): [Posicion(0, 1), Posicion(0, 6)],
            Pieza(PERRO, DORADO): [Posicion(0, 2), Posicion(0, 5)],
            Pieza(CAMELLO, DORADO): [Posicion(0, 3)],
            Pieza(ELEFANTE, DORADO): [Posicion(0, 4)],
            Pieza(CONEJO, PLATEADO): [Posicion(6, c) for c in range(ANCHO)],
            Pieza(CABALLO, PLATEADO): [Posicion(7, 0), Posicion(7, 7)],
            Pieza(GATO, PLATEADO): [Posicion(7, 1), Posicion(7, 6)],
            Pieza(PERRO, PLATEADO): [Posicion(7, 2), Posicion(7, 5)],
            Pieza(CAMELLO, PLATEADO): [Posicion(7, 3)],
            Pieza(ELEFANTE, PLATEADO): [Posicion(7, 4)],
        }
        self.assertCountEqual(res.keys(), esperado.keys())
        for pieza, posiciones in esperado.items():
            self.assertCountEqual(res[pieza], posiciones)

    def test_cumple_la_especificacion_en_tablero_ya_empezado(self):
        t = tablero_8x8_ya_empezado()
        res = posiciones_de_las_piezas(Juego(t, DORADO, 0))

        for i in range(ALTO):
            for k in range(ANCHO):
                casilla: Casilla = t[i][k]
                if casilla == VACIA:
                    self.assertNotIn(casilla, res)
                else:
                    self.assertIn(casilla, res)
                    self.assertIn(Posicion(i, k), res[casilla])

        for pieza, posiciones in res.items():
            for pos in posiciones:
                self.assertEqual(t[pos.fila][pos.columna], pieza)

# TEST #53 - Extras
class test_todos_los_movimientos_posibles(unittest.TestCase):
    def test_todos_los_movimientos_posibles(self):
        t = tablero_8x8_una_pieza()
        j = Juego(t, DORADO, 0)
        movimientos = todos_los_movimientos_posibles(j)

        res: list[Movimiento] = [
            Movimiento(MOVER_A_SECAS, Posicion(3, 5), [NORTE]),
            Movimiento(MOVER_A_SECAS, Posicion(3, 5), [ESTE]),
            Movimiento(MOVER_A_SECAS, Posicion(3, 5), [OESTE]),
        ]
        self.assertEqual(len(movimientos), len(res))

    def test_tablero_vacio(self):
        j = Juego(tablero_8x8_vacio(), DORADO, 0)
        self.assertEqual(todos_los_movimientos_posibles(j), [])

    def test_sin_pasos_disponibles(self):
        j = Juego(tablero_8x8_inicial_ejemplo(), DORADO, MAX_PASOS)
        self.assertEqual(todos_los_movimientos_posibles(j), [])

    def test_una_pieza_conejo_dorado(self):
        j = Juego(tablero_8x8_una_pieza(), DORADO, 0)
        origen = Posicion(3, 5)
        esperado = [
            Movimiento(MOVER_A_SECAS, origen, [NORTE]),
            Movimiento(MOVER_A_SECAS, origen, [ESTE]),
            Movimiento(MOVER_A_SECAS, origen, [OESTE]),
        ]
        self.assertCountEqual(todos_los_movimientos_posibles(j), esperado)

    def test_inicial_turno_dorado(self):
        j = Juego(tablero_8x8_inicial_ejemplo(), DORADO, 0)
        esperado = []
        for columna in range(ANCHO):
            esperado.append(Movimiento(MOVER_A_SECAS, Posicion(1, columna), [NORTE]))
        self.assertCountEqual(todos_los_movimientos_posibles(j), esperado)

    def test_inicial_turno_plateado(self):
        j = Juego(tablero_8x8_inicial_ejemplo(), PLATEADO, 0)
        esperado = []
        for columna in range(ANCHO):
            esperado.append(Movimiento(MOVER_A_SECAS, Posicion(6, columna), [SUR]))
        self.assertCountEqual(todos_los_movimientos_posibles(j), esperado)

    def test_camello_dorado_arrastra_y_empuja(self):
        j = Juego(tablero_8x8_ya_empezado_camello_dorado_empuja_conejo_plateado(), DORADO, 0)
        res = todos_los_movimientos_posibles(j)
        acciones = []
        for m in res:
            acciones.append(m.accion)
        self.assertIn(ARRASTRAR, acciones)
        self.assertIn(EMPUJAR, acciones)

    def test_con_un_solo_paso_restante_no_hay_movimientos_de_dos_pasos(self):
        j = Juego(tablero_8x8_ya_empezado_camello_dorado_empuja_conejo_plateado(), DORADO, MAX_PASOS - 1)
        res = todos_los_movimientos_posibles(j)
        self.assertTrue(len(res) > 0)
        for m in res:
            self.assertEqual(len(m.pasos), 1)

    def test_cumple_la_especificacion_en_tablero_ya_empezado(self):
        j = Juego(tablero_8x8_ya_empezado(), DORADO, 0)
        res = todos_los_movimientos_posibles(j)
        self.assertTrue(len(res) > 0)
        for i in range(len(res)):
            for k in range(i + 1, len(res)):
                self.assertNotEqual(res[i], res[k])
        for m in res:
            self.assertTrue(movimiento_bien_formado(m))
            self.assertTrue(puede_realizar_movimiento(j, m))

    def test_arrastrar_en_el_borde(self):
        t = leer_tablero([
            "--------",  # 7
            "--------",  # 6
            "--------",  # 5
            "--------",  # 4
            "Mr------",  # 3
            "--------",  # 2
            "--------",  # 1
            "--------",  # 0
        ])
        j = Juego(t, DORADO, 0)
        arrastres = []
        for m in todos_los_movimientos_posibles(j):
            if m.accion == ARRASTRAR:
                arrastres.append(m)
        origen = Posicion(3, 0)
        esperado = [
            Movimiento(ARRASTRAR, origen, [NORTE, OESTE]),
            Movimiento(ARRASTRAR, origen, [SUR, OESTE]),
        ]
        self.assertCountEqual(arrastres, esperado)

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
