#Estructuras de control Condicionales IF (SI) - ELSE (NO)


#Encontrar numero mayor o menor que
x = int(input("ingrese un numero:"))
        
if (x < 0):             #si se cumple
    print("x es menor que cero") 
elif(x >0):
    print("x es mayor")
else:                   #sino se cumple
    print("x es cero")

print("Adios")



# Encontrar numero par o impar colocando una variable 
X = 3

if X %2 == 0:
    print(X, "es par")
else:
    print(X, "es impar")
    
    
    
# Encontrar numero par o impar con input en consola
x = int(input("ingrese un numero: "))
 
if (x %2 == 0):         #si se cumple
    print(x, "es par")
else:                   #sino se cumple
    print("es impar")

print("Adios")