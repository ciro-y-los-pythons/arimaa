# Recuperatorio

## FEAT #54 - copiar_juego 

```Python
problema copiar_juego (in j1: Juego, inout j2:Juego) : dict⟨Posición, Casilla⟩ {
    requiere { juegoBienFormado (j1) ∧ juegoBienFormado(j2) }
    requiere { j1.turno = j2.turno }
    requiere { j1.pasosConsumidos = j2.pasosConsumidos }
    asegura { juegoBienFormado (j2) }
    asegura { j2 = j1 }
    asegura {
        Para cada posición p que se encuentre dentro del tablero ,
        si j2 @pre y j2 coinciden en la posición p,
        entonces p no se encuentra definida en el diccionario res.
    }
    asegura {
        Para cada posición p que se encuentre dentro del tablero ,
        si j2 @pre y j2 difieren en la posición p,
        entonces p se encuentra definida en el diccionario res
        y res[p] es la casilla que se encuentra en la posición p del juego j2 @pre .
    }
}
```

## FEAT #55 - todas_las_posibles_capturas

```Python
aux esCaptura (in j: Juego, in m: Movimiento) {
    existe j': Juego. (
        movimientoBienFormado (m)
        ∧ puedeRealizarMovimiento (j, m)
        ∧ juegoPostMovimiento (j, j', m)
        ∧ # piezas (j.tablero, oponente (j.turno)) > # piezas (j'.tablero, oponente(j.turno))
    )
}

problema todas_las_posibles_capturas (in j: Juego) : seq ⟨Movimiento⟩ {
    requiere { juegoBienFormado (j) }
    asegura { para todo m: Movimiento . (m ∈ res ←→ esCaptura (m)) }
}
```

