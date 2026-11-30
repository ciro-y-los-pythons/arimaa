from template.definiciones import *

#### Funciones ya dadas


def son_posiciones_vecinas(pos1: Posicion, pos2: Posicion) -> bool:  # pragma: no cover
    return (pos1.fila == pos2.fila and abs(pos1.columna - pos2.columna) == 1) or (
        pos1.columna == pos2.columna and abs(pos1.fila - pos2.fila) == 1
    )


def direccion_desde_hasta(
    pos1: Posicion, pos2: Posicion
) -> Direccion:  # pragma: no cover
    assert son_posiciones_vecinas(pos1, pos2)
    if pos1.fila < pos2.fila:
        return NORTE
    elif pos1.fila > pos2.fila:
        return SUR
    elif pos1.columna < pos2.columna:
        return ESTE
    else:
        return OESTE


def pasar_turno(j: Juego) -> Juego:  # pragma: no cover
    return Juego(j.tablero, oponente(j.turno), 0)


#### Ejercicio 1


# FEAT #00 - Problema
def tablero_bien_formado(t: Tablero) -> bool:
    """Verifica si el Tablero se encuentra con las medidas correspondientes (8 x 8)

    Args:
        t: Tablero a Verificar.

    Returns:
        Si el Tablero se encuentra con las medidas correspondientes True, Sino False
        (|t| = ALTO ∧ ∀ i:Z.(0 ≤ i < |t| → |t[i]| = ANCHO))
    """
    if len(t) != ALTO:
        return False
    for i in t:
        if len(i) != ANCHO:
            return False
    return True

# FEAT #01 - Problema
def posicion_en_tablero(pos: Posicion) -> bool:
    """Verifica si la posición ingresada Existe dentro del Tablero (8 x 8)

    Args:
        pos: Posición a Verificar.

    Returns:
        Si la posición ingresada no excede las medidas del Tablero: True, Sino False
        (0 ≤ pos.fila < Alto ∧ 0 ≤ pos.columna < Ancho)
    """
    es_fila_valida: bool = 0 <= pos.fila and pos.fila < ALTO
    es_columna_valida: bool = 0 <= pos.columna and pos.columna < ANCHO
    es_posicion_valida: bool = es_fila_valida and es_columna_valida
    return es_posicion_valida

# FEAT #02 - Problema
def movimiento_bien_formado(m: Movimiento) -> bool:
    """
    Verifica si el movimiento parte de un origen valido y si la cantidad de pasos coincide con la accion

    PRE: True

    Args:
        m: Movimiento a verificar

    Returns:
        Si la posicion de origen existe en el tablero y la cantidad de pasos coincide con la accion: True, sino False
        {posiciónEnTablero(m.origen)
        ∧ (m.acción = Mover_a_secas → |m.pasos| = 1)
        ∧ (m.acción = Arrastrar → |m.pasos| = 2)
        ∧ (m.acción = Empujar → |m.pasos| = 2)}

    """
    if posicion_en_tablero(m.origen):
        if len(m.pasos) == 1:
            return m.accion == MOVER_A_SECAS
        elif len(m.pasos) == 2:
            return m.accion == ARRASTRAR or m.accion == EMPUJAR

    return False

# FEAT #03 - Problema
def juego_bien_formado(j: Juego) -> bool:
    """Verifica que el tablero este bien y los pasos esten dentro del limite.

    PRE: True

    Args:
        j: El estado del juego a revisar.

    Returns:
        Si el tablero y los pasos están dentro de los límites: True, Sino False
        (tableroBienFormado (j.tablero) ∧ 0 ≤ j.pasosConsumidos < Max_pasos)
    """
    es_tablero_valido: bool = tablero_bien_formado(j.tablero)
    son_pasos_validos: bool = 0 <= j.pasos_consumidos and j.pasos_consumidos < MAX_PASOS

    es_juego_valido: bool = es_tablero_valido and son_pasos_validos
    return es_juego_valido


#### Ejercicio 2

# FEAT #04 - Problema
def posicion_vecina_hacia(pos: Posicion, d: Direccion) -> Posicion:
    """
    Devuelve la posicion a la que quiero mover la pieza

    Args:
        pos (posicion): posicion actual
        d   (Dirección): dirección a la que quiero mover

    Returns:
        Posicion (Posicion): posicion despues de mover a la dirección indicada
    """
    posicion_vecina: Posicion
    if d == SUR:
        posicion_vecina = Posicion(fila=pos.fila - 1, columna=pos.columna)
    elif d == NORTE:
        posicion_vecina = Posicion(fila=pos.fila + 1, columna=pos.columna)
    elif d == ESTE:
        posicion_vecina = Posicion(fila=pos.fila, columna=pos.columna + 1)
    else: # Si no es SUR, NORTE o ESTE, necesariamente es OESTE (definido en template)
        posicion_vecina = Posicion(fila=pos.fila, columna=pos.columna - 1)
    return posicion_vecina

# FEAT #05 - Auxiliar
def casilla_en_posicion(t: Tablero, p: Posicion) -> Casilla:
    """
    Args:
        t   (Tablero): Tablero del Juego, en él se busca la posición.
        pos (Posición): Posición en la que se busca la casilla.

    Returns:
        bool: si esta vacía la celda en la {pos} dentro del {t}

    Requires:
        tableroBienFormado (t) ∧ posiciónEnTablero (pos)
    """
    casilla: Casilla = t[p.fila][p.columna]
    return casilla

# FEAT #06 - Auxiliar
def hay_figura_de_color(t: Tablero, pos: Posicion, f: Figura, col: Color) -> bool:
    """
    Verfica si hay una {Pieza} de determinada {Figura} y {Color} en cierta {Posicion} del {Tablero}

    Requires:
        True

    Arguments:
        t    (Tablero): Tablero en el que se busca la Pieza
        pos (Posicion): Posición de la Pieza a buscar
        f     (Figura): Figura con que tiene que coincidir
        col    (Color): Color con el que tiene que coincidir

    Returns:
        bool: Si hay una {f} de cierto {col} en la {pos} del {t}
        {posiciónEnTablero(pos) ∧ ¬hayCasillaVacía(t, pos)}
    """
    if not posicion_en_tablero(pos):
        return False
    if hay_casilla_vacia(t, pos):
        return False

    pieza_encontrada: Casilla = casilla_en_posicion(t, pos)
    es_la_misma_figura: bool = pieza_encontrada.figura == f
    es_el_mismo_color: bool = pieza_encontrada.color == col

    return es_la_misma_figura and es_el_mismo_color

# FEAT #07 - Problema
def hay_casilla_vacia(t: Tablero, pos: Posicion) -> bool:
    """Verifica si la casilla del {t} ubicada en la {pos} está vacía

    Args:
        t   (Tablero): Tablero del Juego, en él se busca la posición.
        pos (Posición): Posición en la que se busca la casilla.

    Returns:
        bool: si esta vacía la celda en la {pos} dentro del {t}
              {posicion_en_tablero(pos) and t[pos.fila][pos.columna] == CasillaVacia}

    Requires:
        bool: {tablero_bien_formado(t) ∧ posicion_en_tablero(pos)}
    """
    casilla: Casilla = t[pos.fila][pos.columna]
    casilla_esta_vacia: bool = casilla == CasillaVacia.VACIA
    return casilla_esta_vacia

# FEAT #08 - Problema
def hay_pieza_de_color(t: Tablero, pos: Posicion, col: Color) -> bool:
    """
    Verifica si hay una Pieza de determinado Color en cierta Posicion del Tablero

    Pre:
        tableroBienFormado(t) ∧ posiciónEnTablero(pos)

    Args:
        t: Tablero en el que se busca la Pieza
        pos: Posición de la Pieza a buscar
        col: Color con el que tiene que coincidir

    Returns:
        bool: Si hay una Pieza de cierto {col} en la {pos} del {t}
    """
    figuras: list[Figura] = [ELEFANTE, CAMELLO, CABALLO, PERRO, GATO, CONEJO]

    for f in figuras:
        if hay_figura_de_color(t, pos, f, col):
            return True

    return False


#### Ejercicio 3

# FEAT #09 - Problema
def hay_casilla_vacia_hacia(t: Tablero, pos: Posicion, d: Direccion) -> bool:
    """
    Verifica si hay una casilla vacia en la direccion a la que se quiere mover

    PRE:
        tableroBienFormado (t) ∧ posiciónEnTablero (pos)

    Args:
        t (tablero): ablero del Juego, en él se busca la posición.
        pos (Posición): Posición en la que se busca la casilla.
        d   (Dirección): direccion a la que se quiere hacer el movimiento

    Returns:
        Bool: retorna True si la casilla vecina esta dentro del tablero y si esta vacia
    """
    posicion_vecina: Posicion = posicion_vecina_hacia(pos, d)
    # Verifico que vecina no haya salido del tablero y que este vacia, si esta fuera del tablero por cortocircuito da False antes de evaluar hay_casilla_vacia
    verificar: bool = posicion_en_tablero(posicion_vecina) and hay_casilla_vacia(t, posicion_vecina)
    return verificar

# FEAT #10 - Auxiliar
def hay_pieza(t: Tablero, pos: Posicion) -> bool:
    """
    Verfica si hay una {Pieza} en cierta {Posicion} del {Tablero}

    PRE:
        tablero_bien_formado(t) ∧ posicion_en_tablero(pos)

    Args:
        t    (Tablero): Tablero en el que se busca la Pieza
        pos (Posicion): Posición de la Pieza a buscar

    Returns:
        ∃ f: Figura. ∃ col: Color. {hay_figura_de_color(t, pos, f, col)}
    """
    casilla_encontrada: Casilla = casilla_en_posicion(t, pos)
    es_una_pieza: bool = casilla_encontrada != VACIA
    return es_una_pieza

# FEAT #11 - Auxiliar
def hay_pieza_amiga_hacia(t: Tablero, pos: Posicion, d: Direccion) -> bool:
    """
    Verifica si hay una pieza amiga en la dirección indicada.
    PRE:
        tablero_bien_formado(t)
        ∧ posicion_en_tablero(pos)
    Args:
        t (Tablero): Tablero en el que se busca la pieza amiga.
        pos (Posicion): Posición de la pieza de origen.
        d (Direccion): Dirección en la que se busca una pieza amiga.
    Returns:
        bool: True si existe una pieza del mismo color en la
        posición vecina hacia d. False en caso contrario.
    """
    if hay_casilla_vacia(t, pos):
        return False
    pos_amiga: Posicion = posicion_vecina_hacia(pos, d)
    if not posicion_en_tablero(pos_amiga):
        return False
    color: Color = casilla_en_posicion(t, pos).color

    return hay_pieza_de_color(t, pos_amiga, color)

# FEAT #12 - Problema
def hay_pieza_amiga_vecina(t: Tablero, pos: Posicion) -> bool:
    """
    Verifica si hay una pieza amiga vecina

    PRE:
        tablero_bien_formado (t) ∧ posición_en_tablero (pos) ∧ hay_pieza (t, pos)

    Args:
        t    (Tablero): Tablero en el que se verifica si hay pieza amiga vecina
        pos  (Posicion): Posición de la p_propia

    Returns:
        Bool: res = True ↔ ∃ d: Direccion.(posicion_en_tablero(posicion_vecina_hacia(pos, d))
                ∧ hay_pieza_de_color(t, posicion_vecina_hacia(pos, d), casilla_en_posicion(t, pos).color)
            )
    """
    color: Color = casilla_en_posicion(t, pos).color
    hay_amiga: bool = False
    direcciones: list[Direccion] = [NORTE, SUR, ESTE, OESTE]

    for direccion in direcciones:
        vecina: Posicion = posicion_vecina_hacia(pos, direccion)
        if posicion_en_tablero(vecina) and hay_pieza_de_color(t, vecina, color):
            hay_amiga = True

    return hay_amiga

# FEAT #13 - Problema
def hay_pieza_enemiga_mas_debil_hacia(t: Tablero, pos: Posicion, d: Direccion) -> bool:
    """
    Verifica si hay una pieza enemiga mas debil hacia cierta direccion

    PRE:
        tablero_bien_formado (t) ∧ posición_en_tablero (pos) ∧ hay_pieza (t, pos)

    Args:
        t    (Tablero): Tablero en el que se verifica si ∃ la p_enemiga
        pos (Posicion): Posición de la p_propia
        d  (Dirección): Dirección en la que se busca la p_enemiga

    Returns:
        Bool:
            True ↔ hay_pieza_enemiga_mas_fuerte_hacia(t, pos_vecina, opuesta(d)))
            ∧ hay_casilla_vacia(t, pos_vecina)
            )
    """
    pos_vecina: Posicion = posicion_vecina_hacia(pos, d)
    hay_enemiga_debil: bool = False

    if posicion_en_tablero(pos_vecina) and not hay_casilla_vacia(t, pos_vecina):
            hay_enemiga_debil = hay_pieza_enemiga_mas_fuerte_hacia(t, pos_vecina, opuesta(d))

    return hay_enemiga_debil

# FEAT #14 - Auxiliar
def hay_pieza_enemiga_mas_fuerte_hacia(t: Tablero, pos: Posicion, d: Direccion) -> bool:
    """
    Verifica si hay una pieza_enemiga más fuerte hacia cierta dirección

    PRE:
        True

    Args:
        t    (Tablero): Tablero en el que se verifica si ∃ la p_enemiga
        pos (Posicion): Posición de la p_propia
        d  (Dirección): Dirección en la que se busca la p_enemiga

    Returns:
        ∃ f: Figura. ∃ col: Color. ∃ pos_enemiga: Posición. ∃ f_enemiga: Figura. (
            hay_figura_de_color (t, pos, f, col)
            ∧ es_posición_vecina_hacia (pos, d, pos_enemiga)
            ∧ hay_figura_de_color (t, pos_enemiga, f_enemiga, oponente(col))
            ∧ fuerza(f) < fuerza(f_enemiga)
        )
    """
    # Verificar ∃ pieza_propia
    casilla_propia_esta_vacia: bool = hay_casilla_vacia(t, pos)
    if casilla_propia_esta_vacia:
        return False
    p_propia: Casilla = casilla_en_posicion(t, pos)

    # Verificar ∃ pieza_vecina
    posicion_vecina: Posicion = posicion_vecina_hacia(pos, d)
    if not posicion_en_tablero(posicion_vecina):
        return False
    if hay_casilla_vacia(t, posicion_vecina):
        return False
    p_vecina: Casilla = casilla_en_posicion(t, posicion_vecina)

    # Verifica si es pieza enemiga
    color_enemigo: Color = oponente(p_propia.color)
    es_p_enemiga: bool = p_vecina.color == color_enemigo
    if not es_p_enemiga:
        return False

    es_p_enemiga_mas_fuerte: bool = fuerza(p_propia.figura) < fuerza(p_vecina.figura)
    return es_p_enemiga_mas_fuerte

# FEAT #15 - Problema
def hay_pieza_enemiga_mas_fuerte_vecina(t: Tablero, pos: Posicion) -> bool:
    """
    Verifica si hay una pieza_enemiga más fuerte alrededor de cierta Posición

    PRE:
        tablero_bien_formado(t)
        ∧ posicion_en_tablero(pos)
        ∧ hay_pieza(t, pos)

    Args:
        t    (in Tablero): Tablero en el que se verifica si ∃ la p_enemiga
        pos (in Posicion): Posición de la p_propia

    Returns:
        Bool: { res = True ←→ hay_pieza_enemiga_mas_fuerte_vecina(t, pos) }
            V { ∃ d: Dirección. hay_pieza_enemiga_mas_fuerte_hacia(t, pos, d) }
    """
    direcciones: list[Direccion] = [NORTE, SUR, ESTE, OESTE]
    for d in direcciones:
        if hay_pieza_enemiga_mas_fuerte_hacia(t, pos, d):
            return True
    return False

# FEAT #16 - Problema
def hay_pieza_congelada(t: Tablero, pos: Posicion) -> bool:
    """
    Verifica si hay una pieza congelada en una posicion

    PRE:
        tableroBienFormado (t) ∧ posiciónEnTablero (pos)

    Args:
        t    (in Tablero): Tablero en el que se verifica si ∃ pieza y si se encuentra congelada o no
        pos (in Posicion): Posición en la que se evalua la condicion de la pieza (si ∃ pieza)

    Returns:
        Bool: True ←→ hay_pieza(t, pos)
            ∧ hay_pieza_enemiga_mas_fuerte_vecina(t, pos)
            ∧ ¬ hay_pieza_amiga_vecina(t, pos)
    """
    if hay_pieza(t, pos):
        pieza_congelada: bool = hay_pieza_enemiga_mas_fuerte_vecina(t, pos) and not hay_pieza_amiga_vecina(t, pos)

        return pieza_congelada

    return False


#### Ejercicio 4


# FEAT #17 - Auxiliar
def direccion_de_movimiento_habilitada(t: Tablero, pos: Posicion, d: Direccion) -> bool:
    """
    Verifica si en la Posicion pos hay una figura y si es CONEJO, que mueva hacia "adelante" con respecto a su color

    PRE:
        True

    Args:
        t (Tablero): Tablero donde deberia estar la figura
        pos (Posicion): Posicion del tablero a verificar
        d (Direccion): Direccion donde se quiere mover la pieza

    Returns:
        Si la figura existe en la pos y es CONEJO:
            - Si es DORADO y d es NORTE True, sino False
            - Si es PLATEADO y d es SUR True, sino False
        Si la figura existe en la pos y no es CONEJO: True, sino False
        Existe f: Figura. Existe col: Color. (hayFiguraDeColor (t, pos, f, col)
        ∧ ((f = Conejo ∧ col = Dorado ) → d != Sur )
        ∧ ((f = Conejo ∧ col = Plateado ) → d != Norte )
    """
    casilla: Casilla = t[pos.fila][pos.columna]

    # Estas 4 lineas siguientes verifican: Si la casilla no es vacia y se puede obtener f y col, necesariamente hay_figura_de_color(t, pos, f, col)
    if casilla == VACIA:
        return False
    f: Figura = casilla.figura
    col: Color = casilla.color

    es_direccion_habilitada: bool

    if f == CONEJO and col == DORADO:
        es_direccion_habilitada = d != SUR
    elif f == CONEJO and col == PLATEADO:
        es_direccion_habilitada = d != NORTE
    else:
        es_direccion_habilitada = True

    return es_direccion_habilitada

# FEAT #18 - Auxiliar
def puede_mover_a_secas(t: Tablero, pos: Posicion, d: Direccion) -> bool:
    """Verifica si la casilla donde se quiere mover la pieza esta vacia
    PRE:
        True

    Args:
        t (Tablero): Tablero a evaluar
        pos (Posicion): Posicion origen de la pieza
        d (Direccion): Direccion hacia donde se quiere mover la pieza

    Returns:
        Si la casilla contigua indicada esta vacia devuelve True, sino False.
    """
    return hay_casilla_vacia_hacia(t,pos,d)

# FEAT #19 - Auxiliar
def puede_arrastrar(t: Tablero, pos: Posicion, d: Direccion, d_arrastre: Direccion) -> bool:
    """
    Verifica si una pieza en la posición pos puede arrastrar a una pieza enemiga.

    Pre:
        tablero_bien_formado(t) ∧ posicion_en_tablero(pos)

    Args:
        t: Tablero de juego.
        pos: Posición de la pieza propia que arrastra.
        d: Dirección hacia la que se mueve la pieza propia.
        d_arrastre: Dirección del arrastre.

    Returns:
        bool: True si hay casilla vacía hacia d y hay una pieza enemiga más débil hacia opuesta(d_arrastre).
    """
    vacia_en_destino: bool = hay_casilla_vacia_hacia(t, pos, d)
    enemiga_debil_en_origen_arrastre: bool = hay_pieza_enemiga_mas_debil_hacia(t, pos, opuesta(d_arrastre))

    return vacia_en_destino and enemiga_debil_en_origen_arrastre

# FEAT #20 - Auxiliar
def puede_empujar(t: Tablero, pos: Posicion, d: Direccion, d_empuje: Direccion) -> bool:
    """
    Verifica si la pieza en pos puede empujar a una pieza enemiga hacia d_empuje.

    Pre:
        tablero_bien_formado(t) ∧ posicion_en_tablero(pos)

    Args:
        t : Tablero de juego.
        pos: Posición de la pieza propia que realiza el empuje.
        d : Dirección hacia la que se encuentra la pieza enemiga.
        d_empuje: Dirección hacia la que se desplaza a la pieza enemiga.

    Returns:
        bool: True si hay una pieza enemiga más débil en la dirección d
              y dicha posición vecina tiene una casilla vacía hacia d_empuje.
    """
    hay_enemiga_debil: bool = hay_pieza_enemiga_mas_debil_hacia(t, pos, d)
    pos_enemiga: Posicion = posicion_vecina_hacia(pos, d)
    vacia_destino_empuje: bool = hay_casilla_vacia_hacia(t, pos_enemiga, d_empuje)

    return hay_enemiga_debil and vacia_destino_empuje

# FEAT #21 - Auxiliar
def puede_realizar_accion(t: Tablero, m: Movimiento) -> bool:
    """
    Verifica si se puede realizar la acción indicada en el movimiento.

    Pre:
        tablero_bien_formado(t) ∧ movimiento_bien_formado(m)

    Args:
        t: Tablero de juego.
        m: Movimiento a evaluar (acción, origen y pasos).

    Returns:
        bool: True si la acción del movimiento es válida según sus reglas específicas.
    """
    es_accion_valida: bool

    if m.accion == MOVER_A_SECAS:
        es_accion_valida = puede_mover_a_secas(t, m.origen, m.pasos[0])
    elif m.accion == ARRASTRAR:
        es_accion_valida = puede_arrastrar(t, m.origen, m.pasos[0], m.pasos[1])
    else: # Si no es MOVER_A_SECAS ni ARRASTRAR, necesariamente es EMPUJAR
        es_accion_valida = puede_empujar(t, m.origen, m.pasos[0], m.pasos[1])

    return es_accion_valida


# FEAT #22 - Problema
def puede_realizar_movimiento(j: Juego, m: Movimiento) -> bool:
    """
    Verifica si se puede realizar el movimiento indicado en el estado actual del juego.

    PRE:
        juego_bien_formado(j) ∧ movimiento_bien_formado(m)

    Args:
        j : Estado actual del juego.
        m : Movimiento a evaluar.

    Returns:
        bool: True si el movimiento es legal para el turno actual, False sino.
    """
    return (
        hay_pieza_de_color(j.tablero, m.origen, j.turno)
        and not hay_pieza_congelada(j.tablero, m.origen)
        and direccion_de_movimiento_habilitada(j.tablero, m.origen, m.pasos[0])
        and (j.pasos_consumidos + len(m.pasos)) <= MAX_PASOS
        and puede_realizar_accion(j.tablero, m)
    )


#### Ejercicio 5


# FEAT #27 - Problema
def activar_trampas(t: Tablero) -> Tablero:
    """
    Genera un tablero válido nuevo, en el cual se activan todas las trampas
    según las condiciones de eliminación de pieza.

    PRE:
        tablero_bien_formado(t)

    Args:
        t (Tablero): Tablero inicial que puede tener piezas en posiciones trampa.

    Returns:
        Tablero: Tablero válido con todas las trampas activadas.
    """
    tablero_con_trampas_activadas: Tablero = []

    for fila in t:
        tablero_con_trampas_activadas.append(fila.copy())

    for posicion_trampa in POSICIONES_TRAMPA:
        casilla: Casilla = tablero_con_trampas_activadas[posicion_trampa.fila][posicion_trampa.columna]
        if casilla != VACIA and not hay_pieza_amiga_vecina(tablero_con_trampas_activadas, posicion_trampa):
            tablero_con_trampas_activadas = genera_tablero_quitando_pieza_en_posicion(
                tablero_con_trampas_activadas, posicion_trampa
            )

    return tablero_con_trampas_activadas

# FEAT #23 - Auxiliar
def tableros_coinciden_en_la_posicion(t1: Tablero, t2: Tablero, pos: Posicion) -> bool:  # Auxiliar
    """Verifica si ambos tableros tienen la misma pieza o casilla vacia en una posicion especifica (pasada por parametro)
    PRE:
        True

    Args:
        t1 (Tablero): Tablero a comparar
        t2 (Tablero): Tablero a comparar
        pos (Posicion): Posicion a evaluar

    Returns:
        Si las posiciones tienen el mismo valor devuelve True, sino False.
    """
    return t1[pos.fila][pos.columna] == t2[pos.fila][pos.columna]

# FEAT #24 - Auxiliar
def tableros_coinciden_salvo_en_la_posicion(t1: Tablero, t2: Tablero, pos: Posicion) -> bool:
    """
    Verifica si ambos tableros tienen los mismos valores en todas las posiciones sin importar pos (pasada por parametro)

    PRE:
        True

    Args:
        t1 (Tablero): Tablero a comparar
        t2 (Tablero): Tablero a comparar
        pos (Posicion): Posicion a evaluar

    Returns:
        Si los tableros tienen el mismo valor en todas las posiciones, sin importar la indicada devuelve True, sino False.
    """
    for fila in range(ALTO):
        for columna in range(ANCHO):
            posicion_evaluada: Posicion = Posicion(fila, columna)
            if posicion_evaluada != pos and not tableros_coinciden_en_la_posicion(t1, t2, posicion_evaluada):
                return False

    return True


# FEAT #25 - Auxiliar
def es_tablero_sacando_pieza(t0: Tablero, t1: Tablero, pos: Posicion) -> bool: # Auxiliar
    """Verifica si t1 es el mismo tablero que t0 pero con una pieza removida en pos
    PRE:
        True

    Args:
        t0 (Tablero): Tablero "inicial"
        t1 (Tablero): Posible tablero con una pieza removida
        pos (Posicion): Posicion a evaluar

    Returns:
        Si los tableros tienen el mismo valor en todas las posiciones y pos es una casilla vacia devuelve True, sino False.
    """
    return tableros_coinciden_salvo_en_la_posicion(t0, t1, pos) and hay_casilla_vacia(t1, pos)

# FEAT #26A - Auxiliar
def es_tablero_despues_de_activar_trampa(t0: Tablero, t1: Tablero, pos_trampa: Posicion) -> bool:
    """Verifica si t1 es el resultado de activar correctamente la trampa indicada por parametro sobre t0
    PRE:
        t0, t1 son tableros validos
        pos_trampa es una posicion trampa valida del juego: (2,2), (2,5), (5,2), (5,5)

    Args:
        t0 (Tablero): Tablero inicial a comparar
        t1 (Tablero): Tablero que se quiere verificar como posterior
        pos_trampa (Posicion): Posicion trampa a evaluar

    Returns:
        bool: True si se cumple alguna de las condiciones
            - Hay una pieza amiga en pos_trampa y t1 es igual a t0
            - NO hay una pieza amiga en pos_trampa y t1 es el resultado de quitar la pieza ubicada en pos_trampa
    """
    se_activaron_trampas_en_pos: bool = False

    if hay_pieza_amiga_vecina(t0,pos_trampa):
        se_activaron_trampas_en_pos = t0 == t1
    else:
        se_activaron_trampas_en_pos = es_tablero_sacando_pieza(t0,t1,pos_trampa)

    return se_activaron_trampas_en_pos

# FEAT #26B - Auxiliar
def es_tablero_despues_de_activar_todas_las_trampas(t0: Tablero, t1: Tablero) -> bool:
    """Verifica que existan cuatro tableros que sean el resultado de activar correctamente todas las trampas (una por una) y si el ultimo de ellos es igual a t1
    PRE:
        t0, t1 son tableros validos

    Args:
        t0 (Tablero): Tablero inicial a comparar, puede tener piezas en trampa como no
        t1 (Tablero): Tablero que se quiere verificar con todas las trampas activadas

    Returns:
        bool: True si el ultimo tablero generado en la iteracion es igual al tablero t1 pasado por parametro
    """
    tablero_a_comparar: Tablero = []

    for fila in t0:
        tablero_a_comparar.append(fila.copy())

    for posicion_trampa in POSICIONES_TRAMPA:
        casilla_en_posicion_trampa: Casilla = tablero_a_comparar[posicion_trampa.fila][posicion_trampa.columna]
        if casilla_en_posicion_trampa != VACIA and not hay_pieza_amiga_vecina(tablero_a_comparar,posicion_trampa):
            tablero_a_comparar = genera_tablero_quitando_pieza_en_posicion(tablero_a_comparar,posicion_trampa)

    return tablero_a_comparar == t1


#### Ejercicio 6

# FEAT #37 - Problema
def realizar_movimiento(j: Juego, m: Movimiento) -> Juego:
    """
    Devuelve un Juego valido a partir del Juego j que es el resultado de realizar el Movimiento m.

    PRE:
        { juegoBienFormado (j) ∧ movimientoBienFormado (m) }
        { puedeRealizarMovimiento (j, m) }

    Args:
        j (Juego): Juego en el estado previo
        m (Movimiento): Movimiento a realizar, que modifica el Juego j

    Returns:
        Juego: Juego valido bien formado que es el estado post movimiento.
        { juegoBienFormado (res) ∧ juegoPostMovimiento (j, res, m) }

    """
    tablero_nuevo: list[list[Casilla]] = [[]]

    if m.accion == MOVER_A_SECAS:
        tablero_nuevo = generar_tablero_mover_a_secas(
            j.tablero, m.origen, m.pasos[0]
        )

    elif m.accion == ARRASTRAR:
        tablero_nuevo = generar_tablero_arrastrar(
            j.tablero, m.origen, m.pasos[0], m.pasos[1]
        )

    else: # Si m.accion no es MOVER_A_SECAS o ARRASTRAR, necesariamente es EMPUJAR
        tablero_nuevo = generar_tablero_empujar(
            j.tablero, m.origen, m.pasos[0], m.pasos[1]
        )

    pasos_nuevos: int = j.pasos_consumidos + len(m.pasos)

    if pasos_nuevos == MAX_PASOS:
        return Juego(tablero_nuevo, oponente(j.turno), 0)

    return Juego(tablero_nuevo, j.turno, pasos_nuevos)


# FEAT #49 - Auxiliar
def generar_tablero_mover_a_secas(t: Tablero, pos: Posicion, d: Direccion) -> Tablero:
    """
    Genera a partir de un tablero t, otro tablero valido moviendo la pieza de pos en direccion d

    PRE:
        tablero_bien_formado(t) ∧
        t[pos.fila][pos.columna] != VACIA ∧
        puede_mover_a_secas(t,pos,d)

    Args:
        t (Tablero): Tablero "inicial", estado anterior
        pos (Posicion): Posicion desde la cual se mueve la pieza
        d (Direccion): Direccion en la que se quiere mover la pieza

    Returns:
        Una copia de t con todas las posiciones iguales, moviendo la pieza en pos hacia direccion d
    """
    destino: Posicion = posicion_vecina_hacia(pos, d)
    casilla: Casilla = t[pos.fila][pos.columna]
    pieza: Pieza = Pieza(casilla.figura,casilla.color)

    tablero_nuevo: Tablero = genera_tablero_poniendo_pieza_en_posicion(t, pieza, destino)
    tablero_nuevo = genera_tablero_quitando_pieza_en_posicion(tablero_nuevo, pos)

    return activar_trampas(tablero_nuevo)


# FEAT #50 - Auxiliar
def generar_tablero_arrastrar(t: Tablero, pos: Posicion, d: Direccion, d_arrastre: Direccion) -> Tablero:
    """
    Genera a partir de un tablero t, otro tablero valido moviendo la pieza propia en direccion d y la enemiga en direccion d_arrastre

    PRE:
        tablero_bien_formado(t) ∧
        t[pos.fila][pos.columna] != VACIA ∧
        puede_arrastrar(t,pos,d,d_arrastre)

    Args:
        t (Tablero): Tablero "inicial", estado anterior
        pos (Posicion): Posicion desde la cual se mueve la pieza propia
        d (Direccion): Direccion en la que se quiere mover la pieza propia
        d_arrastre (Direccion): Direccion hacia la que se arrastra la pieza enemiga

    Returns:
        Una copia de t con todas las posiciones iguales, moviendo la pieza propia en pos hacia direccion d y la enemiga en d_arrastre
    """
    pos_hueco: Posicion = posicion_vecina_hacia(pos, d)
    pos_enemiga: Posicion = posicion_vecina_hacia(pos, opuesta(d_arrastre))

    casilla_propia: Casilla = t[pos.fila][pos.columna]
    casilla_enemiga: Casilla = t[pos_enemiga.fila][pos_enemiga.columna]

    pieza_propia: Pieza = Pieza(casilla_propia.figura,casilla_propia.color)
    pieza_enemiga: Pieza = Pieza(casilla_enemiga.figura,casilla_enemiga.color)

    tablero_nuevo: Tablero = genera_tablero_poniendo_pieza_en_posicion(t, pieza_propia, pos_hueco)
    tablero_nuevo = genera_tablero_quitando_pieza_en_posicion(tablero_nuevo, pos)

    tablero_nuevo = genera_tablero_poniendo_pieza_en_posicion(tablero_nuevo, pieza_enemiga, pos)
    tablero_nuevo = genera_tablero_quitando_pieza_en_posicion(tablero_nuevo, pos_enemiga)

    return activar_trampas(tablero_nuevo)


# FEAT #51 - Auxiliar
def generar_tablero_empujar(t: Tablero, pos: Posicion, d: Direccion, d_empuje: Direccion) -> Tablero:
    """
    Genera a partir de un tablero t, otro tablero valido moviendo la pieza propia en direccion d y la enemiga en direccion d_empuje

    PRE:
        tablero_bien_formado(t) ∧
        t[pos.fila][pos.columna] != VACIA ∧
        puede_empujar(t,pos,d,d_empuje)

    Args:
        t (Tablero): Tablero "inicial", estado anterior
        pos (Posicion): Posicion desde la cual se mueve la pieza propia
        d (Direccion): Direccion en la que se quiere mover la pieza propia
        d_arrastre (Direccion): Direccion hacia la que se empuja la pieza enemiga

    Returns:
        Una copia de t con todas las posiciones iguales, moviendo la pieza propia en pos hacia direccion d y la enemiga en d_arrastre
    """
    pos_enemiga: Posicion = posicion_vecina_hacia(pos, d)
    pos_hueco: Posicion = posicion_vecina_hacia(pos_enemiga, d_empuje)

    casilla_propia: Casilla = t[pos.fila][pos.columna]
    casilla_enemiga: Casilla = t[pos_enemiga.fila][pos_enemiga.columna]

    pieza_propia: Pieza = Pieza(casilla_propia.figura,casilla_propia.color)
    pieza_enemiga: Pieza = Pieza(casilla_enemiga.figura,casilla_enemiga.color)

    tablero_nuevo: Tablero = genera_tablero_poniendo_pieza_en_posicion(t, pieza_enemiga, pos_hueco)
    tablero_nuevo = genera_tablero_quitando_pieza_en_posicion(tablero_nuevo, pos_enemiga)

    tablero_nuevo = genera_tablero_poniendo_pieza_en_posicion(tablero_nuevo, pieza_propia, pos_enemiga)
    tablero_nuevo = genera_tablero_quitando_pieza_en_posicion(tablero_nuevo, pos)

    return activar_trampas(tablero_nuevo)


# FEAT #28 - Auxiliar
def es_tablero_poniendo_pieza(t0: Tablero, t1: Tablero, pos: Posicion, f: Figura, col: Color) -> bool:
    """Verifica si t1 es el tablero resultante de agregar (o cambiar) una pieza en la Posicion pos, de Figura f y Color col
    PRE:
        True

    Args:
        t0 (Tablero): Tablero "inicial"
        t1 (Tablero): Posible tablero con una pieza removida
        pos (Posicion): Posicion a evaluar
        f (Figura): Figura de la pieza en tablero t1
        col (Color): Color de la pieza en tablero t1

    Returns:
        Si los tableros tienen el mismo valor en todas las posiciones y en t1[pos.fila][pos.columna] hay una pieza con Figura f y Color col True, sino False.
    """
    return tableros_coinciden_salvo_en_la_posicion(t0, t1, pos) and hay_figura_de_color(t1, pos, f, col)

# FEAT #29 - Auxiliar
def es_tablero_trasladando_pieza(t0: Tablero, t1: Tablero, pos_origen: Posicion, pos_destino: Posicion) -> bool: # Auxiliar
    """Verifica si t1 es el tablero resultante de mover a partir de t0 una pieza desde la pos_origen hacia pos_destino
    PRE:
        True

    Args:
        t0 (Tablero): Tablero "inicial", estado anterior
        t1 (Tablero): Tablero "sucesor", estado posterior
        pos_origen (Posicion): Posicion desde donde parte la pieza
        pos_destino (Posicion): Posicion donde la pieza deberia haber ido

    Returns:
        Si en pos_origen hay una pieza, t0 es un estado previo y t1 es un estado posterior: True, sino False
        Existe f: Figura. Existe col: Color. Existe t_intermedio: Tablero. (
        hayFiguraDeColor (t0, pos_origen , f , col)
        ∧ esTableroSacandoPieza (t0 , t_intermedio , pos_origen )
        ∧ esTableroPoniendoPieza (t_intermedio , t1 , pos_destino , f , col)

    """
    pieza_origen: Casilla = t0[pos_origen.fila][pos_origen.columna]

    if pieza_origen == VACIA:
        return False

    f: Figura = pieza_origen.figura
    col: Color = pieza_origen.color

    t_intermedio: Tablero = genera_tablero_quitando_pieza_en_posicion(t0,pos_origen)

    return es_tablero_sacando_pieza(t0,t_intermedio,pos_origen) and es_tablero_poniendo_pieza(t_intermedio,t1,pos_destino,f,col)

# FEAT #30 - Auxiliar
def tablero_post_mover_a_secas(t0:Tablero, t1: Tablero, pos: Posicion, d: Direccion) -> bool:
    """Verifica si t1 es el resultado de mover la pieza indicada en pos a la direccion d y si se activaron todas las trampas

    PRE:
        True

    Args:
        t0 (Tablero): Tablero origen
        t1 (Tablero): Tablero posterior que se quiere validar
        pos (Posicion): Posicion origen de la pieza
        d (Direccion): Direccion hacia la cual se mueve la pieza

    Returns:
        bool: True si t1 es el resultado de mover la pieza en direccion d y se activaron todas las trampas
    """
    pos_destino: Posicion = posicion_vecina_hacia(pos,d)
    casilla_pieza_a_mover: Casilla = t0[pos.fila][pos.columna]
    pieza_a_mover: Pieza = Pieza(casilla_pieza_a_mover.figura,casilla_pieza_a_mover.color)

    if not posicion_en_tablero(pos_destino):
        return False

    tablero_intermedio: Tablero = genera_tablero_poniendo_pieza_en_posicion(t0,pieza_a_mover,pos_destino)

    tablero_intermedio = genera_tablero_quitando_pieza_en_posicion(tablero_intermedio,pos)

    se_traslado_pieza: bool = es_tablero_trasladando_pieza(t0,tablero_intermedio,pos,pos_destino)

    es_mover_a_secas: bool = puede_mover_a_secas(t0,pos,d) and se_traslado_pieza

    return es_mover_a_secas and es_tablero_despues_de_activar_todas_las_trampas(tablero_intermedio,t1)

# FEAT #31 - Auxiliar
def genera_tablero_quitando_pieza_en_posicion(t: Tablero, pos: Posicion) -> Tablero: # Auxiliar
    """Genera a partir de un tablero t, otro tablero valido sin la pieza indicada en pos
    PRE:
        tablero_bien_formado(t)

    Args:
        t (Tablero): Tablero "inicial", estado anterior
        pos (Posicion): Posicion donde se quiere ubicar una casilla vacia

    Returns:
        Una copia de t con todas las posiciones iguales, salvo pos, cuya pieza (o vacia) es reemplazada por VACIA
    """
    t_nuevo: Tablero = []
    for fila in t:
        t_nuevo.append(fila.copy())

    t_nuevo[pos.fila][pos.columna] = VACIA

    return t_nuevo

# FEAT #31 - Auxiliar
def genera_tablero_poniendo_pieza_en_posicion(t: Tablero, p: Pieza, pos: Posicion) -> Tablero:
    """Genera a partir de un tablero t, otro tablero valido insertando una pieza en pos
    PRE:
        tablero_bien_formado(t)

    Args:
        t (Tablero): Tablero "inicial", estado anterior
        p (Pieza): Pieza que se quiere insertar
        pos (Posicion): Posicion donde se quiere ubicar una pieza

    Returns:
        Una copia de t con todas las posiciones iguales, salvo pos, cuya pieza (o vacia) es reemplazada por p (Pieza)
    """
    t_nuevo: Tablero = []
    for fila in t:
        t_nuevo.append(fila.copy())

    t_nuevo[pos.fila][pos.columna] = p

    return t_nuevo

# FEAT #31 - Auxiliar
def tablero_post_arrastrar(t0: Tablero, t1: Tablero, pos: Posicion, d: Direccion, d_arrastre: Direccion) -> bool:
    """
    Verifica si t1 es el tablero posterior a arrastrar
    una pieza desde t0.

    PRE:
        es_tablero_valido(t0)
        ∧ es_tablero_valido(t1)
        ∧ posicion_en_tablero(pos)

    Args:
        t0 (Tablero): Tablero inicial.
        t1 (Tablero): Tablero posterior a verificar.
        pos (Posicion): Posicion origen de la pieza propia.
        d (Direccion): Direccion del movimiento propio.
        d_arrastre (Direccion): Direccion del arrastre enemigo.

    Returns:
        bool: res = True ↔
            ∃ pos_hueco, pos_enemiga: Posicion.
            ∃ t_intermedio_1, t_intermedio_2: Tablero.

            esPosicionVecinaHacia(pos, d, pos_hueco)
            ∧ esPosicionVecinaHacia(
                pos, opuesta(d_arrastre), pos_enemiga
            )
            ∧ esTableroTrasladandoPieza(
                t0, t_intermedio_1, pos, pos_hueco
            )
            ∧ esTableroTrasladandoPieza(
                t_intermedio_1, t_intermedio_2,
                pos_enemiga, pos
            )
            ∧ esTableroDespuesDeActivarTodasLasTrampas(
                t_intermedio_2, t1
            )
    """
    pos_hueco: Posicion = posicion_vecina_hacia(pos, d)
    pos_enemiga: Posicion = posicion_vecina_hacia(pos, opuesta(d_arrastre))

    if not posicion_en_tablero(pos_hueco) or not posicion_en_tablero(pos_enemiga):
        return False

    if hay_casilla_vacia(t0, pos) or hay_casilla_vacia(t0, pos_enemiga):
        return False

    casilla_propia: Casilla = t0[pos.fila][pos.columna]
    casilla_enemiga: Casilla = t0[pos_enemiga.fila][pos_enemiga.columna]

    pieza_propia: Pieza = Pieza(casilla_propia.figura,casilla_propia.color)
    pieza_enemiga: Pieza = Pieza(casilla_enemiga.figura,casilla_enemiga.color)

    t_intermedio_1: Tablero = genera_tablero_poniendo_pieza_en_posicion(t0, pieza_propia, pos_hueco)
    t_intermedio_1 = genera_tablero_quitando_pieza_en_posicion(t_intermedio_1, pos)
    t_intermedio_2: Tablero = genera_tablero_poniendo_pieza_en_posicion(t_intermedio_1, pieza_enemiga, pos)
    t_intermedio_2 = genera_tablero_quitando_pieza_en_posicion(t_intermedio_2, pos_enemiga)

    # Verificar ambos traslados
    traslado_propio: bool = es_tablero_trasladando_pieza(t0, t_intermedio_1, pos, pos_hueco)
    traslado_enemigo: bool = es_tablero_trasladando_pieza(t_intermedio_1, t_intermedio_2, pos_enemiga, pos)
    trampas_correctas: bool = es_tablero_despues_de_activar_todas_las_trampas(t_intermedio_2, t1)

    return traslado_propio and traslado_enemigo and trampas_correctas

# FEAT #32 - Auxiliar
def tablero_post_empujar(t0: Tablero, t1: Tablero, pos: Posicion, d: Direccion, d_empuje: Direccion) -> bool:
    """Verifica si t1 es el resultado de mover una pieza en Direccion d y empujar enemiga en Direccion d_empuje

    PRE:
        es_tablero_valido(t0)
        ∧ es_tablero_valido(t1)
        ∧ posicion_en_tablero(pos)

    Args:
        t0 (Tablero): Tablero inicial a verificar
        t1 (Tablero): Tablero que se quiere verificar como posterior
        pos (Posicion): Posicion origen donde esta la pieza propia
        d (Direccion): Direccion hacia donde se quiere mover la pieza propia
        d_empuje (Direccion): Direccion hacia donde se quiere empujar la pieza enemiga

    Returns:
    bool: True si se puede empujar una pieza enemiga y t1 coincide con el tablero resultante de trasladar ambas piezas y activar todas las trampas.
    """
    pos_enemiga: Posicion = posicion_vecina_hacia(pos,d)
    pos_hueco: Posicion = posicion_vecina_hacia(pos_enemiga,d_empuje)

    if not posicion_en_tablero(pos_enemiga) or not posicion_en_tablero(pos_hueco):
        return False

    casilla_propia: Casilla = t0[pos.fila][pos.columna]
    casilla_enemiga: Casilla = t0[pos_enemiga.fila][pos_enemiga.columna]

    pieza_propia: Pieza = Pieza(casilla_propia.figura,casilla_propia.color)
    pieza_enemiga: Pieza = Pieza(casilla_enemiga.figura,casilla_enemiga.color)

    # Genera un tablero nuevo que tiene la pieza enemiga en la posicion donde se la quiere mover, sobreescribiendo lo que haya
    tablero_intermedio_1: Tablero = genera_tablero_poniendo_pieza_en_posicion(t0,pieza_enemiga,pos_hueco)
    # Actualiza el tablero, quitando la pieza enemiga que se empujo de su posicion inicial
    tablero_intermedio_1 = genera_tablero_quitando_pieza_en_posicion(tablero_intermedio_1,pos_enemiga)

    # Genera un tablero que tiene la pieza que se quiere mover, sobreescribiendo la posicion enemiga
    tablero_intermedio_2 : Tablero = genera_tablero_poniendo_pieza_en_posicion(tablero_intermedio_1,pieza_propia,pos_enemiga)
    # Actualiza el tablero, quitando la pieza que se movio de la posicion inicial
    tablero_intermedio_2 = genera_tablero_quitando_pieza_en_posicion(tablero_intermedio_2,pos)

    # Verifica si los movimientos son correctos
    se_empujo_pieza_enemiga: bool = es_tablero_trasladando_pieza(t0,tablero_intermedio_1,pos_enemiga,pos_hueco)
    se_traslado_pieza_propia: bool = es_tablero_trasladando_pieza(tablero_intermedio_1,tablero_intermedio_2,pos,pos_enemiga)

    es_movimiento_empujar: bool = puede_empujar(t0,pos,d,d_empuje) and se_empujo_pieza_enemiga and se_traslado_pieza_propia

    return es_movimiento_empujar and es_tablero_despues_de_activar_todas_las_trampas(tablero_intermedio_2,t1)

# FEAT #33 - Auxiliar
def tablero_post_movimiento(t0: Tablero, t1: Tablero, m: Movimiento) -> bool:
    """
    Verifica si t1 es el tablero resultante de realizar el movimiento m sobre el tablero t0.

    PRE:
        es_tablero_valido(t0)
        ∧ es_tablero_valido(t1)
        ∧ movimiento_bien_formado(m)

    Args:
        t0 (Tablero): Tablero inicial.
        t1 (Tablero): Tablero posterior a verificar.
        m (Movimiento): Movimiento que se quiere realizar.

    Returns:
        bool: True si y solo si t1 es el tablero resultante de realizar el movimiento m sobre t0, cumpliendo alguna de las siguientes condiciones:
        -Si m.accion = MOVER_A_SECAS, entonces
        tablero_post_mover_a_secas(t0, t1, m.origen, m.pasos[0]).
        -Si m.accion = ARRASTRAR, entonces
        tablero_post_arrastrar(
          t0, t1, m.origen, m.pasos[0], m.pasos[1]).
        -Si m.accion = EMPUJAR, entonces
        tablero_post_empujar(t0, t1, m.origen, m.pasos[0], m.pasos[1]).

        False en caso contrario
    """
    es_tablero_post_movimiento: bool

    #Evaluo el tipo de accion del movimiento y evaluo el tablero posterior
    if m.accion == MOVER_A_SECAS:
        es_tablero_post_movimiento = tablero_post_mover_a_secas(t0, t1, m.origen, m.pasos[0])
    elif m.accion == ARRASTRAR:
        es_tablero_post_movimiento = tablero_post_arrastrar(t0, t1, m.origen, m.pasos[0], m.pasos[1])
    else: # Si no es MOVER_A_SECAS o ARRASTRAR, necesariamente es EMPUJAR (definido en template)
        es_tablero_post_movimiento = tablero_post_empujar(t0, t1, m.origen, m.pasos[0], m.pasos[1])

    return es_tablero_post_movimiento

# FEAT #34 - Auxiliar
def hay_que_cambiar_de_turno(j: Juego, m: Movimiento) -> bool: # Auxiliar
    """Contabiliza los pasos que se hicieron en un turno y verifica si se llego a la cantidad maxima
    PRE:
        True

    Args:
        j (Juego): Juego actual, contiene la cantidad de pasos ya consumidos
        m (Movimiento): Movimiento que se produce, suma la cantidad de pasos correspondiente

    Returns:
        Si la suma de pasos ya consumidos y la cantidad de pasos del moviemiento supera la maxima permitida por turno: True, sino False
    """
    pasos_totales: int = j.pasos_consumidos + len(m.pasos)

    return pasos_totales == MAX_PASOS

# FEAT #35 - Auxiliar
def juego_con_turno_posiblemente_avanzado(j0: Juego, j1: Juego, m: Movimiento) -> bool:
    """Verifica si un juego (j1) cambio de turno o no
    PRE:
        True

    Args:
        j0 (Juego): Estado del juego previo
        j1 (Juego): Estado del juego posterior
        m (Movimiento): Movimiento realizado, suma la cantidad de pasos correspondiente (si el turno cambia debe ser 0, sino suma la cantidad de pasos)

    Returns:
        Si j0 ya consumio sus pasos, j1 debe ser un nuevo turno y tener 0 pasos consumidos y,
        Si j0 no consumio sus pasos, j1 debe ser del mismo turno y tener la misma cantidad de pasos consumidos que su estado previo + actual jugado
        Caso contrario, devuelve False
        (hayQueCambiarDeTurno (j0, m) → (j1 . turno = oponente (j0.turno) ∧ j1.pasosConsumidos = 0))
        ∧ (¬hayQueCambiarDeTurno (j0, m) → (j1.turno = j0.turno ∧ j1.pasosConsumidos = j0.pasosConsumidos + |m.pasos|))

    """
    es_avanzado: bool

    if hay_que_cambiar_de_turno(j0,m):
        es_avanzado = j1.turno == oponente(j0.turno) and j1.pasos_consumidos == 0
    else:
        es_avanzado = j1.turno == j0.turno and j1.pasos_consumidos == (j0.pasos_consumidos + len(m.pasos))

    return es_avanzado

# FEAT #36 - Auxiliar
def juego_post_movimiento(j0: Juego, j1: Juego, m: Movimiento) -> bool:
    """
    Verifica si el Juego j1 tiene el Tablero correcto, resultado de realizar el Movimiento m en el Tablero del Juego j0 y si j1 tiene el cambio de turno correcto con respecto a j0.

    PRE:
        juego_bien_formado(j0)
        ∧ juego_bien_formado(j1)
        ∧ movimiento_bien_formado(m)

    Args:
        j0 (Juego): Estado del juego previo
        j1 (Juego): Estado del juego posterior
        m (Movimiento): Movimiento realizado

    Returns:
        Bool: True ↔ (j1 es el Juego posterior a j0 realizando el Movimiento m) ∧ (j1 cambio de turno, o no, si j0.pasos_consumidos + m.pasos > 3)
    """
    tablero_correcto: bool = tablero_post_movimiento(j0.tablero, j1.tablero, m)
    turno_correcto: bool = juego_con_turno_posiblemente_avanzado(j0, j1, m)
    return tablero_correcto and turno_correcto


#### Ejercicio 7

# FEAT #38 - Auxiliar
def posicion_en_fila_inicial(pos: Posicion, col: Color) -> bool:
    """
    Verifica si una p_propia se encuentra en su posición inicial

    Requires:
        True

    Arguments:
        pos (in Posicion): Posición de la p_propia
        col    (in Color): Color de la p_propia

    Returns:
        Bool: Si la pieza de cierto Color se encuentra en su fila inicial
            { (col = Dorado → pos. fila == 0) ∧ (col = Plateado → pos. fila == 7) }
    """
    p_dorada_en_inicial: bool = col == DORADO and pos.fila == 0
    p_plateada_en_inicial: bool = col == PLATEADO and pos.fila == 7

    return p_dorada_en_inicial or p_plateada_en_inicial

# FEAT #39 - Auxiliar
def hay_conejo_en_fila_inicial_oponente(j: Juego, col: Color)-> bool:
    """
    Verifica si hay un Conejo en la fila inicial del oponente

    PRE:
        True

    Args:
        j (Juego): Juego a evaluar
        col (Color): Color del conejo del cual se evalúa su posición

    Returns:
        bool: Si hay un Conejo en la fila inicial del oponente
    """
    fila_inicial_oponente: int = 0 if oponente(col) == DORADO else 7

    for columna in range(8):
        if hay_figura_de_color(j.tablero, Posicion(fila_inicial_oponente,columna), CONEJO, col):
            return True

    return False

# FEAT #40 - Auxiliar
def es_inicio_de_turno(j: Juego, col: Color) -> bool:
    """Verifica si un juego (j) es el primero de un turno
    PRE:
        True

    Args:
        j (Juego): Juego a evaluar
        col (Color): Color del turno

    Returns:
        Si el turno del juego coincide con el color pasado por parametro y todavia no se consumieron pasos: True, sino False
    """
    return j.turno == col and j.pasos_consumidos == 0

# FEAT #41 - Auxiliar
def hay_conejo_en_tablero(j: Juego, col: Color) -> bool:
    """Verifica si hay al menos un conejo en el tablero

    PRE:
        es_juego_valido(j)

    Args:
        j (Juego): Juego a evaluar
        col (Color): Color del conejo del cual se evalua su existencia

    Returns:
        Si en alguna posicion valida del tablero hay un conejo: True, sino False
        Existe pos: Posición. hayFiguraDeColor (j.tablero, pos, Conejo, col)
    """
    for fila in range(8):
        for columna in range(8):
            if hay_figura_de_color(j.tablero,Posicion(fila,columna),CONEJO,col):
                return True

    return False

# FEAT #42 - Auxiliar
def reune_condiciones_de_ganar(j: Juego, col: Color) -> bool:
    """
    Verifica si el Jugador de cierto Color reúne condiciones de ganar

    Arguments:
        j   (Juego):
        col (Color):

    Returns:
        hay_conejo_en_fila_inicial_oponente(j, col)
        v ¬ hay_conejo_en_tablero(j, oponente (col))
    """
    return hay_conejo_en_fila_inicial_oponente(j, col) or not hay_conejo_en_tablero(j, oponente(col))

# FEAT #43 - Auxiliar
def reune_condiciones_de_ganar_exclusivas(j: Juego, col: Color) -> bool:
    """
    Verifica si el jugador de cierto Color puede ganar y su oponente no

    Arguments:
        j   (Juego): Juego actual
        col (Color): color del Jugador a verificar condiciones

    Returns:
        bool: Si el jugador del Color puede ganar y su oponente no
    """
    puede_ganar_el_jugador: bool = reune_condiciones_de_ganar(j, col)
    no_puede_ganar_el_oponente: bool = not reune_condiciones_de_ganar(j, oponente(col))

    return puede_ganar_el_jugador and no_puede_ganar_el_oponente

# FEAT #44 - Auxiliar
def es_jugador_ganador(j: Juego , col: Color) -> bool:
    """
    Verifica si el jugador del tal color es el ganador del juego

    Args:
        j   (Juego): juego en el que se verifica
        col (Color): color del jugador a verficar

    Returns:
        bool: Si el jugador de cierto Color es el ganador
    """
    es_turno_del_oponente: bool = es_inicio_de_turno(j, oponente(col))
    puede_ganar_el_jugador: bool = reune_condiciones_de_ganar(j, col)

    es_turno_del_jugador: bool = es_inicio_de_turno(j, col)
    solo_puede_ganar_el_jugador: bool = reune_condiciones_de_ganar_exclusivas(j, col)

    condicion_de_ganar_1: bool = es_turno_del_oponente and puede_ganar_el_jugador
    condicion_de_ganar_2: bool = es_turno_del_jugador and solo_puede_ganar_el_jugador

    return condicion_de_ganar_1 or condicion_de_ganar_2

# FEAT #45 - Problema
def hay_ganador_determinado(j: Juego) -> bool:
    """
    Verifica si existe un jugador ganador en el estado actual del juego.

    PRE:
        juego_bien_formado(j)

    Args:
        j: Estado actual del juego.

    Returns:
        bool: True si el jugador DORADO o el PLATEADO es ganador, False en caso contrario.
    """
    return es_jugador_ganador(j, DORADO) or es_jugador_ganador(j, PLATEADO)

# FEAT #46 - Problema
def ganador_del_juego(j: Juego) -> Color:
    """
    Devuelve el Color del jugador que ganó el juego.

    Arguments:
        j: Estado actual del juego.

    Returns:
        Color: DORADO si el jugador dorado es el ganador, PLATEADO en caso contrario.
    """
    gana_dorado: bool = es_jugador_ganador(j, DORADO)

    if gana_dorado:
        return DORADO
    else:
        return PLATEADO


#### Extras
# FEAT #52 - Extras
def posiciones_de_las_piezas(j: Juego) -> dict[Pieza, list[Posicion]]:
    """
    PRE:
        juego_bien_formado(j)

    Arguments:
        j: Estado actual del juego

    Returns:
        dict: clave: pieza, valor: posiciones en las que está esa pieza dentro del tablero
    """
    diccionario: dict[Pieza, list[Posicion]] = {}

    for fila in range(ALTO):
        for columna in range(ANCHO):
            if j.tablero[fila][columna] != VACIA:
                casilla_act: Casilla = j.tablero[fila][columna]
                pieza: Pieza = Pieza(casilla_act.figura, casilla_act.color)

                if pieza not in diccionario:
                    diccionario[pieza] = []

                diccionario[pieza].append(Posicion(fila, columna))

    return diccionario

# FEAT #53 - Extras
def todos_los_movimientos_posibles(j: Juego) -> list[Movimiento]:
    """
    Genera todos los movimientos que se pueden realizar en el estado actual del juego.

    PRE:
        juego_bien_formado(j)

    Args:
        j (Juego): Estado actual del juego.

    Returns:
        list[Movimiento]: Movimientos bien formados y realizables, sin repetidos.
    """
    direcciones: list[Direccion] = [NORTE, SUR, ESTE, OESTE]
    movimientos: list[Movimiento] = []

    for fila in range(ALTO):
        for columna in range(ANCHO):
            origen: Posicion = Posicion(fila, columna)

            for d1 in direcciones:
                vecina_d1: Posicion = posicion_vecina_hacia(origen, d1)

                if posicion_en_tablero(vecina_d1):
                    candidato: Movimiento = Movimiento(MOVER_A_SECAS, origen, [d1])
                    if puede_realizar_movimiento(j, candidato):
                        movimientos.append(candidato)

                    for d2 in direcciones:
                        candidato = Movimiento(ARRASTRAR, origen, [d1, d2])
                        if puede_realizar_movimiento(j, candidato):
                            movimientos.append(candidato)

                        destino_empuje: Posicion = posicion_vecina_hacia(vecina_d1, d2)
                        if posicion_en_tablero(destino_empuje):
                            candidato = Movimiento(EMPUJAR, origen, [d1, d2])
                            if puede_realizar_movimiento(j, candidato):
                                movimientos.append(candidato)

    return movimientos

#### Recu Extras

def copiar_juego (j1: Juego, j2: Juego) ->dict[Posicion, Casilla]:
    posicion_diferente:dict ={}
    for fila in range(ALTO):
        for columna in range(ANCHO):
            if j1.tablero[fila][columna]!=j2.tablero[fila][columna]:
                posicion_diferente[(fila, columna)]=j2.tablero[fila][columna]
                j2.tablero[fila][columna]=j1.tablero[fila][columna]
    return posicion_diferente


# FEAT #55 - Recu Extras - Problema
def todas_las_posibles_capturas(j: Juego) -> list[Movimiento]:
    """
    Genera una lista de todos los Movimientos que permitirian al turno capturar pieza del oponente

    PRE:
        juego_bien_formado(j)
    
    Args:
        j (Juego): Estado del juego
    
    Returns:
        list[Movimiento]: Una lista con todos los posibles Movimientos tal que para todo m:Movimiento. (m ∈ res ←→ esCaptura (m))
    """
    todos_los_movimientos_posibles: list[Movimiento] = todos_los_movimientos_posibles(j)

    movimientos_que_capturan: list[Movimiento] = []
    for movimiento in todos_los_movimientos_posibles:
        if es_captura(j, movimiento):
            movimientos_que_capturan.append(movimiento)
    
    return movimientos_que_capturan

# FEAT #55 - Recu Extras - Auxiliar
def es_captura(j: Juego, m: Movimiento) -> bool:
    """
    Verifica si el Movimiento m aplicado al Juego j provoca la captura de una pieza del oponente

    PRE:
        juego_bien_formado(j)
    
    Args:
        j (Juego): Estado del juego
        m (Movimiento): Movimiento que se realiza y que afecta el estado del juego
    
    Returns:
        bool: True si existe j_prima: Juego
                    movimiento_bien_formado (m)
                    ∧ puede_realizar_movimiento (j , m)
                    ∧ juego_post_movimiento(j , j_prima, m)
                    ∧ numero_piezas(j.tablero , oponente(j.turno)) > numero_piezas(j_prima.tablero , oponente(j .turno))
    """
    movimiento_bien_formado: bool = movimiento_bien_formado(m)
    puede_realizar_movimiento: bool = puede_realizar_movimiento(j, m)
    movimiento_valido: bool = movimiento_bien_formado and puede_realizar_movimiento
    
    j_prima: Juego = realizar_movimiento(j, m)
    se_realizo_movimiento: bool = juego_post_movimiento(j, j_prima, m)
    se_capturo_pieza:bool = numero_piezas(j.tablero, oponente(j.turno)) > numero_piezas(j_prima.tablero, oponente(j.turno))
    movimiento_captura_pieza: bool = se_realizo_movimiento and se_capturo_pieza

    return movimiento_valido and movimiento_captura_pieza

# FEAT #55 - Recu Extras - Auxiliar
def numero_piezas(t: Tablero, col: Color) -> int:
    """
    Devuelve la cantidad de Piezas de un Color col en un Tablero t

    PRE:
        tablero_bien_formado(t)
    
    Args:
        t (Tablero): Tablero a evaluar
        col (Color): Color de las Piezas que se contabilizan
    
    Returns:
        int: Cantidad de Piezas del Color col
    """

    cantidad: int = 0
    
    for fila in range(ALTO):
        for columna in range(ANCHO):
            casilla: Casilla = t[fila][columna]

            if casilla != VACIA and casilla.color == col:
                cantidad += 1
    
    return cantidad