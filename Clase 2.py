# Conversion de tipo de datos

nombre = "danny"
edad = 34
estatura = 45.6
es_mayor_edad = True

type(estatura)

int(3.14)
float(5)
int(-3.9999)
int("123")

a = int("123")

str(23.87)
str(True)

#Cadena de caracteres

hola mundo #los caracteres se cuentan desde cero izq a der
0123456789  #los caracteres se cuentan -1 de der a izq

"un divertido "+"programa "+"de "+"radio" #se debe colocar los espacios 

5 *" programas" #se escribe las veces indicadas 


palabra = "hola mundo"
len(palabra)
print(palabra[6]) #obtener letra de acuerdo al digito ingresado


palabra = "hola mundo"
len(palabra)
print(palabra[:]) #muestra todo el mensaje 

palabra = "hola mundo"
len(palabra)
print(palabra[3:]) #muestra desde el numero de digito indicado izq a der 

palabra = "hola mundo"
len(palabra)
print(palabra[:3]) #muestra los 3 primeros digitos


nombre = "Veronica"
nombre [-4:-2]

nombre = "Veronica"
nombre [:3]

nombre = "Veronica"
nombre [3:]

#Busqueda de letra 

cadena = "hola"
cadena.index('a') #si la cadena esta, tanto index como find funciona igual 
cadena.find('a')

cadena = "hola"
cadena.index('ha') #si la cadena esta en index error, con find retorna -1
cadena.find('ha')

#Formato

cadena = "bienvenido a mi aplicacion"
print(cadena.capitalize()) #convierte la primera letra en mayuscula

cadena = "Hola Mundo"
print(cadena.lower()) # convierte todo a minusculas

cadena = "Hola Mundo"
print(cadena.upper()) #convierte todo a mayusculas

cadena = "hola mundo"
print(cadena.title()) #primera letra de cada palabra en mayusculas

#Eliminar Caracteres

cadena = "   ww.espol.edu.com   "
print(cadena.strip()) #Elimina los espacios 

buscar = "nombre apedillo"
reemplazar_por = "juan Perez"
print("Estimado Sr. nombre apedillo:".replace(buscar,reemplazar_por))

#Manejo de Entrada (input)

name = input("ingrese su dato: ") #todos los datos deben ser str
dato = int(input("ingrese su dato: ")) #se convierte en int, float

print("Su nombre es", nombre,"su edad es", edad,"y su estarura",estatura) #se muestra en una sola linea 
print("Su nombre es", nombre,"\nsu edad es", edad,"\ny su estarura",estatura) # \n se da enter y se muestra tres lineas
print("Su nombre es", nombre,"\tsu edad es", edad,"\t su estarura",estatura) # \t se da un tab para separar el texto
print("Su nombre es %s" % nombre)
print("Su nombre es %s su edad es %d y su estatura es %.1f" % (nombre,edad,estatura))
#       %s string  // %d digito o int  //  %f Float .1 se especifica los decimales
                    
                    
print("Su nombre es '%s'" % nombre)  #Se coloca variable comilla simple
print("Su nombre es \"%s\"" % nombre) # Se coloca variable en doble comilla             
print('Su nombre es "%s"' % nombre) #Se inicia con comilla simple y se coloca comillas dobles 


#area de un circulo 

radio = float(input("ingrese el valor del radio: "))
pi = 3.1416
area = pi * radio ** 2
print("El area es: ", area)

























