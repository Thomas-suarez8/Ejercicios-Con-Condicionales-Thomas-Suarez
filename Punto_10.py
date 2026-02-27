#Juego de Piedra, Papel o Tijera Escribe un programa donde el usuario ingrese su opción y el programa genere una opción aleatoria para la computadora (usando import random).
#Utiliza condicionales para determinar quién gana, quién pierde o si hay un empate.

import random

def jugar():
    opciones = ['Piedra', 'Papel', 'Tijera']

    jugador = input('¿Piedra, Papel , Tijera?: ')

    if jugador not in opciones:
        print('ERROR: Opción no válida')
        return

    eleccion = random.choice(opciones)
    print(f'El computador eligió: {eleccion}')

    if jugador == eleccion:
        print('¡Es un empate!')
    elif (jugador == 'Piedra' and eleccion == 'Tijera') or \
         (jugador == 'Papel' and eleccion == 'Piedra') or \
         (jugador == 'Tijera' and eleccion == 'Papel'):
         print('Ganaste')

    else:
        print('Perdiste')

jugar()