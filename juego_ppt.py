
#Desafio
# 1. Colocar el nombre en la segunda solicitud. OK
# 2. Lo ingresado por el usuario sea lowercase que compare minuscula con minuscula. OK
# 3. mas de un turno con el bucle while. ok

print("Juego de piedra, papel o tijera")

nombre1 = input("ingresa nombre jugador 1: ")
nombre2 = input("ingresa nombre jugador 2: ")

while True:

    jugada1 =input( f"Hola {nombre1}, elige piedra, papel o tijera: ").lower()
    jugada2 =input(f"Hola {nombre2}, elige piedra, papel o tijera: ").lower()

    if jugada1 == jugada2:
        print("Empate!")
    elif (jugada1 == "piedra" and jugada2 == "tijera") or \
     (jugada1 == "tijera" and jugada2 == "papel") or \
     (jugada1 == "papel" and jugada2 == "piedra"):
        print("Ha ganado ", nombre1)
    else:
        print("Ha ganado ", nombre2)
