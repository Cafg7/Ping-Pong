# Variables que mantienen su valor durante la partida.
ancho = 12  # Borde derecho: columna 12; el izquierdo es 0.
alto = 8  # Borde inferior: fila 8; el superior es 0.
meta = 5  # Puntos necesarios para ganar.

# Variables que pueden cambiar durante la partida.
puntos_1 = 0  # Puntos acumulados del jugador 1.
puntos_2 = 0  # Puntos acumulados del jugador 2.
paleta_1 = 4  # Fila central de la paleta izquierda; ocupa filas 3, 4 y 5.
paleta_2 = 4  # Fila central de la paleta derecha; ocupa filas 3, 4 y 5.
pelota_x = 6  # Columna inicial de la pelota: centro horizontal.
pelota_y = 4  # Fila inicial de la pelota: centro vertical.
paso_x = 1  # 1 mueve a la derecha; -1 mueve a la izquierda.
paso_y = 1  # 1 mueve hacia abajo; -1 mueve hacia arriba.
control_1 = ""  # Orden que introduce el jugador 1.
control_2 = ""  # Orden que introduce el jugador 2.

# Instrucciones para los dos jugadores.
print("PING-PONG POR TURNOS")
print("Jugador 1: w = subir, s = bajar, 0 = quedarse")
print("Jugador 2: i = subir, k = bajar, 0 = quedarse")
print("Cada paleta ocupa tres filas: su centro, una arriba y una abajo.")
print("La pelota avanza una casilla por turno. Gana quien llega a 5.")

# INICIO DE LA PARTIDA: cada vuelta es un turno; termina cuando alguien llega a 5 puntos.
while puntos_1 < meta and puntos_2 < meta:
    print("Marcador:", puntos_1, "-", puntos_2)
    print("Pelota: columna", pelota_x, "fila", pelota_y)
    print("Centro paleta 1:", paleta_1, "Centro paleta 2:", paleta_2)
    control_1 = input("Jugador 1 (w/s/0): ")
    control_2 = input("Jugador 2 (i/k/0): ")

    # Solo avanzar si ambos controles son validos.
    if (control_1 == "w" or control_1 == "s" or control_1 == "0") and (control_2 == "i" or control_2 == "k" or control_2 == "0"):
        # Mover las paletas sin salir de sus limites.
        if control_1 == "w" and paleta_1 > 1:
            paleta_1 = paleta_1 - 1
        elif control_1 == "s" and paleta_1 < alto - 1:
            paleta_1 = paleta_1 + 1

        if control_2 == "i" and paleta_2 > 1:
            paleta_2 = paleta_2 - 1
        elif control_2 == "k" and paleta_2 < alto - 1:
            paleta_2 = paleta_2 + 1

        # La pelota avanza una casilla por turno valido.
        pelota_x = pelota_x + paso_x
        pelota_y = pelota_y + paso_y

        # Rebotes en los bordes superior e inferior.
        if pelota_y == 0 or pelota_y == alto:
            paso_y = -paso_y
            print("Rebote en borde superior o inferior.")

        # Cada paleta ocupa su fila central y una fila a cada lado.
        if pelota_x == 1 and paso_x == -1:
            if pelota_y >= paleta_1 - 1 and pelota_y <= paleta_1 + 1:
                paso_x = 1
                print("Rebote en paleta 1.")
        elif pelota_x == ancho - 1 and paso_x == 1:
            if pelota_y >= paleta_2 - 1 and pelota_y <= paleta_2 + 1:
                paso_x = -1
                print("Rebote en paleta 2.")

        # Un borde lateral alcanzado da un punto al rival.
        if pelota_x == 0:
            puntos_2 = puntos_2 + 1
            print("Punto para jugador 2.")
        elif pelota_x == ancho:
            puntos_1 = puntos_1 + 1
            print("Punto para jugador 1.")

        # Tras un punto, centrar las posiciones si la partida continua.
        if (pelota_x == 0 or pelota_x == ancho) and puntos_1 < meta and puntos_2 < meta:
            pelota_x = 6
            pelota_y = 4
            paleta_1 = 4
            paleta_2 = 4
            paso_x = -paso_x
            paso_y = 1
            print("Nuevo saque desde el centro.")
    else:
        print("Control incorrecto. No se movio ninguna paleta ni la pelota.")

# Mostrar el resultado al salir del bucle.
print("Marcador final:", puntos_1, "-", puntos_2)
if puntos_1 == meta:
    print("Ganador: jugador 1.")
else:
    print("Ganador: jugador 2.")
