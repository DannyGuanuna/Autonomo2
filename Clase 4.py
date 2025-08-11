#Estructura de control iteractivas
# TIPOS DE ESTRUCTURAS 

#FOR - RANGE

Palabra = "hola"
substrg=Palabra[0:3]


x = list(range(5)) #range
y = list(range(4,10,2)) #range


for i in range(3): #for + range
    print(i)
    
print("-------") 

for item in range(4,10): #for + range va la secuencia de los numeros colocados 
    print(item)

print("-------") 

for a in range(4,10,2): # for + range se salta dependiendo el ultimo numero
    print(a)



#FOR
x = int(input("cuantos numeros desea ingresar: "))
print("usted ingreso el numero %s " % x)

for i in range(x) :
    print('----------')
    print(i)
    m = int(input("ingrese el numero %s: " % str(i+1)))
   # i = i+2
    print(i)
    print("-----------")
    


#Encontrar letra en las palabras
palabra = input("Ingrese palabra: ")
contador_as = 0
for letra in palabra:
    print(letra)
    if letra == 'a':
        print("encontrado")
        contador_as = contador_as + 1

num = 5.34
print("en la palabra %s hay %d de as y el numero %.2f" % (palabra,contador_as,num))

# metodo largo 
print("en la palabra " + palabra + " hay " + str(contador_as) +" de as")



#WHILE
i = 0 
while i < 3:
    print(i)
    i = i+1
    
print("fin del script")



#Ingreso de numeros 
x = int(input("cuantos numeros desea ingresar: "))
print("Usted ingreso el numero %d " % x)
i = 0
while i < x:
    m = int(input("Ingrese el numero %s: " % str(i+1)))
    i=i+2
    
print("fin del script")

#FOR + FOR
#Tablas de multiplicar
print("Este programa muestra las tablas de multiplicar del 1 al 10 ")

for x in range(1,5): # for padre mantiene el numero 
    print("\ntabla del %d \n " % x)
    
    for y in range(1,13): #for hijo el valor por el que multiplica 
        print("%d x %d = %d" % (x,y,x*y))
        
print("\nFin del script\n")





#BREAK EN EL FOR
palabra = input("Ingrese palabra: ")
contador_as = 0
for letra in palabra:
    print(letra)
    if letra == 'a':
        print("encontrado")
        contador_as = contador_as + 1
        break # luego del break no se imprime 
        print("esto no se imprime")
    

print("en la palabra %s hay %d de as " % (palabra,contador_as))

#iMPRIMA LA POSICION DE LA PRIMERA OCURRENCIA DE UNA LETRA A 
palabra = input("Ingrese palabra: ")
i = 0
for letra in palabra:
    print(letra)
    if letra == 'a':
        print("esta es la posicion %d" % i)
        break
    i=i+1
    
print("Termino")



#BREAK EN EL WHILE
i = 0 
while i<10:
    print(i)
    i=i+1
    

var = 10
while var > 0:
    var = var - 1
    if var == 5: # NO PASA DEL 5 O EL VALOR COLOCADO 
        break
    print("valor actual de la variable : " + str(var))
    
print("Fin del script")


#WHILE - TRUE

num = 0
while True:
    print("escoga una opcion de menu")
    print("1. Jugar")
    print("2. Salir")
    num = int(input("Ingrese la opcion: "))
    if (num == 1 or num == 2):
        break
    
print("Usted ingreso la opcion %d " % num)
    
    




    






























