# Ping-Pong por turnos

**Proyecto integrador de Lógica de Programación**  
**Nombre del proyecto:** El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas  
**Estudiante:** Cristopher Freire  
**Fecha:** 13 de diciembre de 2026

## Objetivo

Desarrollar un juego de Ping-Pong para dos personas en una misma computadora. La versión final dibuja la cancha en la consola para que cada jugador pueda ver la pelota y las paletas antes de decidir su movimiento, sin tener que interpretar coordenadas.

## Funcionalidades

- Muestra la cancha y el marcador antes de cada turno.
- Recibe una orden por jugador. Si alguna es inválida, no avanza el turno.
- Mueve la pelota, calcula los rebotes y registra los puntos.
- Anuncia al ganador cuando un jugador llega a cinco puntos.

## Cómo ejecutar el juego

Descarga [`Ping_Pong.py`](Ping_Pong.py) y ejecútalo con Python 3: `python Ping_Pong.py`. No requiere instalar bibliotecas adicionales.

| Jugador | Subir | Bajar | No mover la paleta |
| --- | --- | --- | --- |
| 1 | `w` | `s` | `0` |
| 2 | `i` | `k` | `0` |

Cada jugador confirma su orden con **Enter** cuando el programa se la solicita.

## Control de versiones

En el historial de `Ping_Pong.py`, el cambio **Cancha visible en consola** registra la incorporación de la función que dibuja la cancha a partir de las posiciones de la pelota y las paletas.
