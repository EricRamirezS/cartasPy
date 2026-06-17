from cards import fireball, icebolt

opcion = int(input("""Seleccione la carta a jugar: 
      1- fireball
      2- icebolt
      """))

# Verificando carta
if opcion == 1:
    print(fireball.effect())
elif opcion == 2:
    print(icebolt.effect())
else:
    print("Carta desconocida")

print("FIN")
