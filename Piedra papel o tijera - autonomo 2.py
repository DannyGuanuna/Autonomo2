#PRYECTO AUTONOMO 2 


#Clase 4
import random # Imprime una opcion aleatoria
num = 0
while True:
    print("Escoga una opcion de menu")
    print("1. Jugar")
    print("2. Salir")
    num = int(input("Ingrese la opcion: "))

    if num== 1:
        print("Eligio jugar: ")
        opciones = ["piedra", "papel", "tijeras"]
        while True:
            eleccion_jugador = input("Elige piedra, papel o tijeras: ")
      
            eleccion_computadora = random.choice(opciones)
            print("La computadora elijio %s" % eleccion_computadora)
            
            if eleccion_jugador == eleccion_computadora:
                print("Empataste")
                
            elif (eleccion_jugador == "piedra" and eleccion_computadora == "tijeras") or \
                 (eleccion_jugador == "papel" and eleccion_computadora == "piedra") or \
                 (eleccion_jugador == "tijeras" and eleccion_computadora == "papel"):
                print("Ganaste")
            else:
                print("Perdiste")
                
            jugar_de_nuevo = input("Jugar de nuevo? (si/no): ")
            if jugar_de_nuevo != "si":
                break
        
            
                    

# Ejemplo de import Random imprime una opcion aleatoria
nombres = ("juan", "carlos", "danny")
nombrealeatorio = random.choice(nombres)
print(nombrealeatorio) # Imprime una fruta aleatoria de la lista
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        