print("Bienvenidos al juego piedra, papel o tijeras.")
vueltas = int(input("Introduzca la cantidad de veces que desean jugar:"))

nombre1=input("Como se llamara el jugador 1:")
nombre2=input("Como se llamara el jugador 2:")

gano1=0
gano2=0

for i in range(vueltas):
    print("Hola", nombre1,". Que elijes? Piedra, papel o tijeras?: ")
    jugador1 = input().lower()
    print("Hola",nombre2,". Que elijes? Piedra, papel o tijeras?: ")
    jugador2 = input().lower()

    condicion1 = (jugador1=="piedra" and jugador2=="tijeras")
    condicion2 = (jugador1=="papel" and jugador2=="piedra")
    condicion3 = (jugador1=="tijeras" and jugador2=="papel")

    if jugador1==jugador2:
        "empate"
    elif condicion1 or condicion2 or condicion3:
        gano1 = gano1 + 1
    else:
        gano2 = gano2 + 1
    

if gano1 == gano2:
    print("Ha sido un empate")
elif gano1 > gano2:
    print("Ha ganado", nombre1)
else:
    print("Ha ganado",nombre2)

print(gano1)
print(gano2)